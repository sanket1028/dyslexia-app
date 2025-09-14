from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage
import openai
import os
import random

class WordGeneratorService:
    def __init__(self):
        self.llm = ChatOpenAI(
            temperature=0.7,
            model_name="gpt-3.5-turbo"
        )
        self.prompt = PromptTemplate(
            input_variables=["difficulty"],
            template="""Generate a random word suitable for dyslexia practice at {difficulty} difficulty level.
            Also generate 3 similar-looking but incorrect options for this word.
            
            The response should be in the following format:
            word: <generated_word>
            meaning: <word_meaning>
            usage: <example_sentence>
            options: <option1>, <option2>, <option3>"""
        )
        self.user_settings = {}
        self.attempts = []

    def generate_word_with_options(self, difficulty="medium"):
        try:
            formatted_prompt = self.prompt.format(difficulty=difficulty)
            messages = [HumanMessage(content=formatted_prompt)]
            response = self.llm.generate([messages])
            
            # Extract the content from the response
            content = response.generations[0][0].text
            
            # Parse the response
            lines = content.strip().split('\n')
            result = {}
            
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    if key.strip() == 'options':
                        # Convert options string to list and shuffle
                        options = [opt.strip() for opt in value.strip().split(',')]
                        result[key.strip()] = options
                    else:
                        result[key.strip()] = value.strip()
            
            # Ensure word is included in options
            if 'word' in result and 'options' in result:
                all_options = result['options'] + [result['word']]
                random.shuffle(all_options)
                result['options'] = all_options
                
            return result
            
        except openai.error.OpenAIError as e:
            raise Exception(f"OpenAI API error: {str(e)}")
        except Exception as e:
            raise Exception(f"Error generating word: {str(e)}")

    def log_attempt(self, word, correct):
        self.attempts.append({"word": word, "correct": correct})

    def update_user_settings(self, settings):
        self.user_settings.update(settings)