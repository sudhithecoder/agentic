from llm import client

deployment_name = "gpt-4o"

def generate_question(skill_name, module_name):
    prompt = f"Generate a followup question that must be asked after a person complete the learning of the {module_name} module of {skill_name} skill"
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[{"role": "system", "content": "You are a follow-up agent"},
                  {"role": "user", "content": prompt}],
        max_tokens=300
    )
    return response.choices[0].message.content

def generate_feedback(question, answer):
    prompt = f"You need to provide feedback to learner's answer - {answer} to the follow-up question - {question}"
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[{"role": "system", "content": "You are a follow-up agent"},
                  {"role": "user", "content": prompt}],
        max_tokens=300
    )
    return response.choices[0].message.content