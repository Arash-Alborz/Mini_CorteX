from inspector import inspect_image
from llm_insight import generate_insight


def main():
    image_path = "image.jpg"  # example image is in the folder src/ >> change path if image elsewhere

    result = inspect_image(image_path)
    insight = generate_insight(result)

    print("\nInspection Result:")
    print(result)

    print("\nLLM Insight:")
    print(insight)


if __name__ == "__main__":
    main()