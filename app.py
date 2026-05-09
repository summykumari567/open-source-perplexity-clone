import textwrap

# Load Knowledge Base
with open("knowledge_base.txt", "r", encoding="utf-8") as file:
    knowledge = file.readlines()

print("\n🔎 Open-Source Perplexity Clone")
print("-" * 50)

query = input("\nAsk a question: ").lower()

results = []

# Simple Search Engine
for line in knowledge:
    if query in line.lower():
        results.append(line.strip())

# Generate AI-style Response
if results:
    print("\n📚 AI Answer:\n")

    for index, result in enumerate(results, start=1):
        wrapped = textwrap.fill(result, width=80)

        print(f"[Source {index}] {wrapped}\n")

    print("💡 Follow-up Question Suggestion:")
    print("Would you like a deeper explanation on this topic?")

    # Save Search History
    with open("search_history.txt", "a", encoding="utf-8") as history:
        history.write(f"Query: {query}\n")

else:
    print("\n❌ No relevant information found.")