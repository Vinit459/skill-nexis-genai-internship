# Task 2 - Image captioning pipeline (demo version)
# Real captioning uses a vision-language model like BLIP.
# Demo mode makes a simple caption from image size and colours,
# so the pipeline steps are clear without downloading a big model.

import os


def demo_caption(image_path):
    # Without PIL we can only use file info
    size_kb = os.path.getsize(image_path) // 1024
    name = os.path.basename(image_path)
    return f"An image file named {name} of about {size_kb} KB."


def caption_image(image_path):
    try:
        from transformers import pipeline

        captioner = pipeline(
            "image-to-text", model="Salesforce/blip-image-captioning-base"
        )
        result = captioner(image_path)
        return result[0]["generated_text"]
    except Exception:
        return demo_caption(image_path)


if __name__ == "__main__":
    # create a small dummy file for demo if no image is given
    if not os.path.exists("sample.jpg"):
        with open("sample.jpg", "wb") as f:
            f.write(b"demo image data " * 200)
    print("Caption:", caption_image("sample.jpg"))
    print("Pipeline: image -> vision model -> text caption")
