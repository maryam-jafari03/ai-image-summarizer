import os
import io
import base64
from fastapi import FastAPI, UploadFile, File, Form, Request, HTTPException
from openai import AsyncOpenAI
from dotenv import load_dotenv
import django
from PIL import Image

os.environ.setdefault("DJANGO_SETTINGS_MODULE","my_django_project.settings")
django.setup()

from rest_framework.authtoken.models import Token
from summarizer.models import Photo
from asgiref.sync import sync_to_async

load_dotenv()

app = FastAPI()

async def get_user_from_token(request:
Request):
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Token "):
        return None
    key = auth.replace("Token ", "").strip()
    token = await sync_to_async(
        Token.objects.select_related("user").filter(key=key).first
    )()
    return token.user if token else None

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

@app.post("/make_summarize")
async def summarize_image(
    request: Request,
    user_info: str = Form(...),
    image: UploadFile = File(...)
):
    if not user_info or not user_info.strip():
        raise HTTPException(status_code=400, detail="user_info is required.")
    if not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image.")
    user = await get_user_from_token(request)
    if not user:
        return {"status": "error", "message": "Unauthorized"}


    try:
        image_content = await image.read()
        image_size = len(image_content)

        try:
            pil_image = Image.open(io.BytesIO(image_content))
            dimensions = pil_image.width * pil_image.height
            pil_image.close()
        except Exception:
            dimensions = 0

        base64_image = base64.b64encode(image_content).decode('utf-8')
        image_url = f"data:{image.content_type};base64,{base64_image}"

        new_photo = await sync_to_async(Photo.objects.create)(
            format = image.content_type,
            size = image_size,
            dimensions = 0,
            owner = user
        )

        prompt_text = f"User Information: {user_info}\n\nPlease summarize the content of this image."

        response = await client.chat.completions.create(
            model="google/gemma-4-26b-a4b-it:free",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_text},
                        {"type": "image_url", "image_url": {"url": image_url}},
                    ]
                }
            ],
            max_tokens=500
        )
        summary = response.choices[0].message.content
        return {
            "status": "success",
            "photo_id": new_photo.id,
            "summary": summary
        }

    except Exception as e:
       return {"status": "error", "message": str(e)}

