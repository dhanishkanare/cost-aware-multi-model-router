from router import route_request


result = route_request(
    """
    Design a detailed architecture for a large-scale
    distributed AI system that handles millions of requests
    per day. Explain load balancing, caching, database
    architecture, fault tolerance, observability, security,
    model serving, and disaster recovery. Compare several
    architectural approaches and explain the trade-offs.
    """
)


print("\n==============================")
print("ANSWER")
print("==============================")

print(result["answer"])


print("\n==============================")
print("MODEL")
print("==============================")

print(result["model"])


print("\n==============================")
print("CONFIDENCE")
print("==============================")

print(result["confidence"])


print("\n==============================")
print("COMPLEXITY")
print("==============================")

print(result["complexity"])


print("\n==============================")
print("INPUT TOKENS")
print("==============================")

print(result["input_tokens"])


print("\n==============================")
print("OUTPUT TOKENS")
print("==============================")

print(result["output_tokens"])


print("\n==============================")
print("TOTAL TOKENS")
print("==============================")

print(result["total_tokens"])


print("\n==============================")
print("COST")
print("==============================")

print(result["cost"])


print("\n==============================")
print("ESCALATED")
print("==============================")

print(result["escalated"])


print("\n==============================")
print("REASON")
print("==============================")

print(result["reason"])