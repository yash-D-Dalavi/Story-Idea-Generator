import os
import google.generativeai as genai


def setup_ai():
    """Configures the Gemini API key."""
    try:
        # Load the API key from Replit Secrets
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Error: GEMINI_API_KEY not found in Replit Secrets.")
            return None
        genai.configure(api_key=api_key)
        # Return the configured model
        return genai.GenerativeModel('gemini-1.5-flash')
    except Exception as e:
        print(f"Error during AI setup: {e}")
        return None


def main():
    """Main function to run the story idea generator."""
    print("--- 📖 Story Idea Generator 📖 ---")
    print("Let's create a unique story idea!")

    # 1. Get user input for the story elements
    genre = input("Enter a genre (e.g., Sci-Fi, Fantasy, Mystery): ")
    theme = input("Enter a theme (e.g., Betrayal, Courage, Discovery): ")
    character = input(
        "Describe a main character (e.g., a shy librarian, a brave astronaut): "
    )

    # 2. Create a detailed and specific prompt for the AI
    prompt = (
        f"Generate a creative and engaging story idea with a clear plot summary. "
        f"The story must be in the '{genre}' genre, "
        f"revolve around the theme of '{theme}', "
        f"and feature a main character who is a '{character}'. "
        f"Provide a unique title for the story and a short paragraph describing the plot."
    )

    print("\n🤖 Generating your story idea... please wait...\n")

    # 3. Call the AI to get the story idea
    model = setup_ai()
    if model:
        try:
            response = model.generate_content(prompt)
            print("--- Your Story Idea ---")
            print(response.text)
            print("-----------------------")
        except Exception as e:
            print(f"An error occurred while generating the story: {e}")


# This line runs the main function when the script is executed
if __name__ == "__main__":
    main()
