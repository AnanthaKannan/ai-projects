import argparse
from pathlib import Path

import torch
from transformers import AutoModelForImageTextToText, AutoProcessor


MODEL_ID = "HuggingFaceTB/SmolVLM2-256M-Video-Instruct"


class ImageAnalyzer:
    def __init__(self) -> None:
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        if self.device.type == "cuda":
            self.dtype = (
                torch.bfloat16
                if torch.cuda.is_bf16_supported()
                else torch.float16
            )
        else:
            self.dtype = torch.float32

        self.processor = AutoProcessor.from_pretrained(MODEL_ID)
        self.model = AutoModelForImageTextToText.from_pretrained(
            MODEL_ID,
            torch_dtype=self.dtype,
        ).to(self.device)
        self.model.eval()

    def analyze(
        self,
        image_path: Path,
        prompt: str = "Describe this image in detail.",
        max_new_tokens: int = 128,
    ) -> str:
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "image", "url": str(image_path.resolve())},
                    {"type": "text", "text": prompt},
                ],
            }
        ]
        inputs = self.processor.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        ).to(self.device, dtype=self.dtype)

        with torch.inference_mode():
            generated_ids = self.model.generate(
                **inputs,
                do_sample=False,
                max_new_tokens=max_new_tokens,
            )

        new_tokens = generated_ids[:, inputs["input_ids"].shape[1] :]
        return self.processor.batch_decode(
            new_tokens,
            skip_special_tokens=True,
        )[0].strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze an image with SmolVLM2 256M."
    )
    parser.add_argument(
        "image",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("default.jpg"),
        help="Path to an image file (defaults to huggiefface/default.jpg)",
    )
    parser.add_argument(
        "--prompt",
        default="Describe this image in detail.",
        help="Question or instruction about the image",
    )
    parser.add_argument(
        "--max-new-tokens",
        type=int,
        default=128,
        help="Maximum number of tokens in the answer",
    )
    args = parser.parse_args()

    if not args.image.is_file():
        parser.error(f"image file does not exist: {args.image}")
    if args.max_new_tokens < 1:
        parser.error("--max-new-tokens must be greater than zero")

    print(ImageAnalyzer().analyze(args.image, args.prompt, args.max_new_tokens))


if __name__ == "__main__":
    main()
