from transformers import pipeline

def main():
    # Initialize the pipeline for text generation
    generator = pipeline("text-generation", model="gpt2")

    # Generate text using the model
    prompt = "In the future, artificial intelligence will"
    output = generator(prompt, max_length=50, num_return_sequences=1, truncation=True)

    # Print the generated text
    print(output[0]['generated_text'])


if __name__ == "__main__":
    main()


