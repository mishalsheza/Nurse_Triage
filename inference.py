import os
import json
from openai import OpenAI
from env.environment import TriageEnv
from tasks.easy import easy_cases
from tasks.medium import medium_cases
from tasks.hard import hard_cases

def run_task(task_name: str, cases: list, client: OpenAI, model_name: str) -> float:
    print("[START]")
    print(f"task: {task_name}\n")
    
    env = TriageEnv(task_cases=cases)
    total_score = 0.0
    
    for case_idx in range(len(cases)):
        observation = env.reset(case_idx)
        
        prompt = f"""You are a hospital triage nurse.
Based on the patient record, classify the urgency into ONE of these THREE labels exactly: 'immediate', 'urgent', 'non-urgent'.
Reply ONLY with the label name.

Patient Record:
{json.dumps(observation, indent=2)}"""

        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_tokens=10
        )
        
        prediction = response.choices[0].message.content.strip().lower()
        
        # Clean prediction if it contains extra quotes/punctuation
        for label in ["immediate", "urgent", "non-urgent"]:
            if label in prediction:
                prediction = label
                break
        
        next_state, reward, done, info = env.step(prediction)
        
        print("[STEP]")
        print(f"input: {json.dumps(observation, indent=2)}")
        print(f"output: {prediction}\n")
        
        total_score += reward
        
    final_score = total_score / len(cases)
    print("[END]")
    print(f"score: {final_score:.2f}\n")
    
    return final_score

def main():
    api_base_url = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
    model_name = os.environ.get("MODEL_NAME", "gpt-4o")
    api_key = os.environ.get("HF_TOKEN", os.environ.get("OPENAI_API_KEY", ""))
    
    if not api_key:
        print("Warning: HF_TOKEN or OPENAI_API_KEY environment variable not set. API calls might fail if authentication is required.")
        
    client = OpenAI(
        base_url=api_base_url,
        api_key=api_key or "dummy_key" # Depending on base_url, key might not be evaluated
    )
    
    tasks = {
        "easy": easy_cases,
        "medium": medium_cases,
        "hard": hard_cases
    }
    
    aggregate_score = 0.0
    
    for task_name, cases in tasks.items():
        score = run_task(task_name, cases, client, model_name)
        aggregate_score += score
        
    print(f"Aggregate Score: {aggregate_score / len(tasks):.2f}")

if __name__ == "__main__":
    main()
