import argparse
import os
import time

try:
    import openai
except ImportError:
    openai = None

class Agent:
    def __init__(self, name: str, persona: str):
        self.name = name
        self.persona = persona
        
    def generate_response(self, transcript: str) -> str:
        if not openai:
            return f"[{self.name} says something interesting, but openai is not installed.]"
            
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return f"[{self.name} needs an OPENAI_API_KEY to speak.]"

        openai.api_key = api_key
        
        sys_prompt = f"You are {self.name}. {self.persona}\nRespond to the ongoing conversation in character. Keep it to 1 or 2 sentences."
        user_prompt = f"Global Transcript:\n{transcript}\n\nWhat do you say or do next?"
        
        try:
            completion = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=100
            )
            return completion.choices[0].message.content.strip()
        except Exception as e:
            return f"[{self.name} mumbles incoherently due to an error: {e}]"

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent RPG Simulator")
    parser.add_argument("--rounds", type=int, default=3, help="Number of conversation rounds")
    args = parser.parse_args()

    agents = [
        Agent("Brom", "You are a grumpy baker who thinks everyone is trying to steal your secret recipes."),
        Agent("Elara", "You are an overly suspicious town guard looking for spies in the city."),
        Agent("Finn", "You are an enthusiastic street urchin trying to sell 'magic' rocks.")
    ]
    
    transcript = "The town square is bustling with activity."
    
    print(f"[*] Starting Agentic City Simulation for {args.rounds} rounds...\n")
    print("==================================================")
    print(transcript)
    
    for round_num in range(1, args.rounds + 1):
        print(f"\n--- Round {round_num} ---")
        for agent in agents:
            # Sleep briefly to avoid rate limits on free tiers
            time.sleep(1)
            response = agent.generate_response(transcript)
            dialogue = f"{agent.name}: {response}"
            print(dialogue)
            
            # Update global transcript
            transcript += f"\n{dialogue}"
            
    print("\n==================================================")
    print("Simulation Complete.")

if __name__ == "__main__":
    main()
