
from tools import calculator, web_search, read_webpage

print("\n===== TEST 1: CALCULATOR =====")

result = calculator("125 * 4 + 50")
print(result)

assert result["success"] is True
assert result["result"] == 550

print("Calculator test PASSED!")


print("\n===== TEST 2: INVALID CALCULATION =====")

result = calculator("__import__('os').system('dir')")
print(result)

assert result["success"] is False

print("Invalid calculation test PASSED!")


print("\n===== TEST 3: WEB SEARCH =====")

result = web_search(
    "Python programming language official documentation",
    max_results=3
)

print(result)

if result["success"] and result["count"] > 0:
    print("Web search test PASSED!")
else:
    print("Web search currently unavailable or returned no results.")
    print("This is an external service issue to investigate.")


print("\n===== TEST 4: WEBPAGE READER =====")

result = read_webpage("https://example.com")

print({
    "success": result["success"],
    "title": result.get("title"),
    "characters_extracted": result.get("characters_extracted")
})

if result["success"]:
    print("Webpage reader test PASSED!")
else:
    print("Webpage reader could not access the test website.")


print("\n===== TEST SUMMARY =====")
print("Calculator: PASSED")
print("Invalid calculation: PASSED")
print("External web services: Check results above.")
