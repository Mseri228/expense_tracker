from anthropic import Anthropic
from db_report import get_spend_per_category

client = Anthropic()

def write_summary(rows):
    data = ",".join(f"{category}: £{total}" for category, total in rows)
    message = client.messages.create(
        model = "claude-sonnet-5-5", 
        max_tokens = 1000,
        messages =[{
            "role": "user",
            "content": f"write a 3 sentence summary of this expenses table {data}"
        }],
    )
    return "".join(block.text for block in message.content if block.type == "text")

if __name__ == "__main__":
    print(write_summary(get_spend_per_category()))
