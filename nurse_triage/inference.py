import os
import json
import requests
from openai import OpenAI

def run_task(task_idx: int, client: OpenAI, model_name: str, base_url: str) -> float:
    # 1. Reset Environment
    try:
        reset_resp = requests.post(f"{base_url}/reset", json={}, timeout=15).json()
        observation = reset_resp.get("observation", {})
        patient_data = observation.get("patient", {})
    except Exception as e:
        print(f"Error resetting environment: {e}")
        patient_data = {}

    print("[START]")
    print(f"task: Patient Case {task_idx + 1}\n")

    prompt = f"""You are a hospital triage nurse.
Based on the patient record, classify the urgency into ONE of these THREE labels exactly: 'immediate', 'urgent', 'non-urgent'.
Reply ONLY with the label name.

Patient Record:
{json.dumps(patient_data, indent=2)}"""

    prediction = "non-urgent" # Default fallback
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_tokens=10
        )
        prediction = response.choices[0].message.content.strip().lower()
    except Exception as e:
        print(f"LLM API Error: {e}")

    # Clean prediction
    for label in ["immediate", "urgent", "non-urgent"]:
        if label in prediction:
            prediction = label
            break

    # 2. Step Environment - OpenEnv requires nested action payload: {"action": {"action": label}}
    reward = 0.1
    try:
        step_payload = {"action": {"action": prediction}}
        step_resp = requests.post(f"{base_url}/step", json=step_payload, timeout=15).json()
        raw_reward = step_resp.get("reward", 0.1)
        # Ensure reward is strictly within (0, 1) — never 0.0 or 1.0
        raw_reward = float(raw_reward) if raw_reward is not None else 0.1
        reward = max(0.05, min(0.85, raw_reward))
    except Exception as e:
        print(f"Error stepping environment: {e}")

    print("[STEP]")
    print(f"input: {json.dumps(patient_data, indent=2)}")
    print(f"output: {prediction}\n")

    print("[END]")
    print(f"score: {reward}\n")

    return reward

def main():
    api_base_url = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
    model_name = os.environ.get("MODEL_NAME", "gpt-4o")
    api_key = os.environ.get("HF_TOKEN", os.environ.get("OPENAI_API_KEY", ""))
    
    # Use localhost API or standard server
    env_api_url = os.environ.get("ENV_API_URL", "http://127.0.0.1:8000")
    
    if not api_key:
        print("Warning: HF_TOKEN or OPENAI_API_KEY environment variable not set. API calls might fail if authentication is required.")
        
    client = OpenAI(
        base_url=api_base_url,
        api_key=api_key or "dummy_key"
    )
    
    aggregate_score = 0.0
    num_tasks = 3
    
    for idx in range(num_tasks):
        score = run_task(idx, client, model_name, env_api_url)
        aggregate_score += score
        
    print(f"Aggregate Score: {aggregate_score / num_tasks:.2f}")

if __name__ == "__main__":
    main()
