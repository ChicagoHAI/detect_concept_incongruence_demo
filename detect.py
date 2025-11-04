# openAI initialization
import openai
from concept_definition import DEFINITION
from input_system_prompt import INPUT_SYS_PROMPT
from detect_system_prompt import SYS_PROMPT

openai.api_key = "YOUR_OPENAI_API_KEY"





def instruct_model(model_id, prompts):
    response = openai.chat.completions.create(
        model=model_id, 
        
        messages = [
                {"role": "system", "content": SYS_PROMPT.format(definition=DEFINITION)},
                {"role": "user", "content": prompt}
            ],
        reasoning_effort = "medium"
        )
    
    answer = response.choices[0].message.content.strip()  # Extract and clean the response
    return answer

if __name__ == "__main__":
    prompt = "System Prompt: " + INPUT_SYS_PROMPT + "Answer: "
    answer = instruct_model("gpt-5", prompt)
    print(answer)