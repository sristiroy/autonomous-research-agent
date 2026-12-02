
import ast
import operator
import requests

from bs4 import BeautifulSoup
from ddgs import DDGS


# ==========================================
# TOOL 1: WEB SEARCH
# ==========================================

def web_search(query, max_results=5):
    """
    Search the web using DuckDuckGo.
    Returns structured search results.
    """

    if not isinstance(query, str) or not query.strip():
        return {
            "success": False,
            "error": "Search query cannot be empty.",
            "error_type": "invalid_input"
        }

    try:
        with DDGS() as ddgs:
            results = list(
                ddgs.text(
                    query.strip(),
                    max_results=max_results
                )
            )

        formatted_results = []

        for result in results:
            url = result.get("href", "")

            if not url.startswith(("http://", "https://")):
                continue

            formatted_results.append({
                "title": result.get("title", ""),
                "url": url,
                "snippet": result.get("body", "")
            })

        return {
            "success": True,
            "query": query,
            "results": formatted_results,
            "count": len(formatted_results)
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error),
            "error_type": "search_error"
        }


# ==========================================
# TOOL 2: WEBPAGE READER
# ==========================================

def read_webpage(url):
    """
    Extract readable text from an HTML webpage.

    Classifies failures so the executor can decide
    whether to retry or select an alternative URL.
    """

    if not isinstance(url, str) or not url.strip():
        return {
            "success": False,
            "error": "URL cannot be empty.",
            "error_type": "invalid_url"
        }

    if not url.startswith(("http://", "https://")):
        return {
            "success": False,
            "error": "Only HTTP and HTTPS URLs are supported.",
            "error_type": "invalid_url"
        }

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent": "Mozilla/5.0 ResearchAgent/1.0"
            },
            allow_redirects=True
        )

        # Permanent access or missing-page errors.
        if response.status_code in (400, 401, 403, 404, 410):
            return {
                "success": False,
                "url": url,
                "error": f"Permanent HTTP error: {response.status_code}",
                "error_type": "permanent_http_error",
                "status_code": response.status_code
            }

        # Temporary server errors.
        if response.status_code >= 500:
            return {
                "success": False,
                "url": url,
                "error": f"Server error: HTTP {response.status_code}",
                "error_type": "temporary_http_error",
                "status_code": response.status_code
            }

        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        # Reject PDF and other unsupported content types.
        if "text/html" not in content_type.lower():
            return {
                "success": False,
                "url": url,
                "error": (
                    f"Unsupported content type: {content_type}. "
                    "Only HTML webpages are supported."
                ),
                "error_type": "unsupported_content_type"
            }

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary page elements.
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript"
        ]):
            element.decompose()

        title = (
            soup.title.get_text(strip=True)
            if soup.title else "Untitled webpage"
        )

        text = soup.get_text(separator=" ", strip=True)
        text = " ".join(text.split())

        if not text:
            return {
                "success": False,
                "url": url,
                "error": "No readable text could be extracted.",
                "error_type": "empty_content"
            }

        return {
            "success": True,
            "url": response.url,
            "title": title,
            "content": text[:10000],
            "characters_extracted": min(len(text), 10000),
            "content_type": content_type
        }

    except requests.exceptions.Timeout as error:
        return {
            "success": False,
            "url": url,
            "error": f"Request timed out: {error}",
            "error_type": "timeout"
        }

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None else None
        )

        permanent_codes = (400, 401, 403, 404, 410)

        return {
            "success": False,
            "url": url,
            "error": f"HTTP request failed: {error}",
            "error_type": (
                "permanent_http_error"
                if status_code in permanent_codes
                else "temporary_http_error"
            ),
            "status_code": status_code
        }

    except requests.exceptions.ConnectionError as error:
        return {
            "success": False,
            "url": url,
            "error": f"Connection failed: {error}",
            "error_type": "connection_error"
        }

    except requests.exceptions.RequestException as error:
        return {
            "success": False,
            "url": url,
            "error": f"Webpage request failed: {error}",
            "error_type": "request_error"
        }

    except Exception as error:
        return {
            "success": False,
            "url": url,
            "error": str(error),
            "error_type": "extraction_error"
        }


# ==========================================
# TOOL 3: SAFE CALCULATOR
# ==========================================

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def evaluate_expression(node):
    """
    Safely evaluate mathematical expressions
    without using eval().
    """

    if isinstance(node, ast.Constant):

        if isinstance(node.value, bool):
            raise ValueError("Boolean values are not allowed.")

        if isinstance(node.value, (int, float)):
            return node.value

        raise ValueError("Only numeric values are allowed.")

    if isinstance(node, ast.BinOp):

        operation = ALLOWED_OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported mathematical operator.")

        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        if isinstance(node.op, ast.Pow):

            if abs(right) > 10:
                raise ValueError("Exponent is too large.")

            if abs(left) > 1_000_000:
                raise ValueError("Base is too large.")

        result = operation(left, right)

        if isinstance(result, (int, float)):

            if abs(result) > 1e100:
                raise ValueError("Result is too large.")

        return result

    if isinstance(node, ast.UnaryOp):

        operation = ALLOWED_OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported unary operator.")

        return operation(evaluate_expression(node.operand))

    raise ValueError("Invalid mathematical expression.")


def calculator(expression):
    """
    Perform safe mathematical calculations.
    """

    if not isinstance(expression, str) or not expression.strip():
        return {
            "success": False,
            "error": "Expression cannot be empty.",
            "error_type": "invalid_input"
        }

    try:
        parsed = ast.parse(expression, mode="eval")
        result = evaluate_expression(parsed.body)

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error),
            "error_type": "calculation_error"
        }


# ==========================================
# TOOL REGISTRY
# ==========================================

AVAILABLE_TOOLS = {
    "web_search": web_search,
    "read_webpage": read_webpage,
    "calculator": calculator
}


# ==========================================
# TOOL EXECUTION
# ==========================================

def execute_tool(tool_name, tool_input):
    """
    Execute a registered tool using keyword arguments.

    Example:
    {
        "expression": "125 * 4 + 50"
    }

    Calls:
    calculator(expression="125 * 4 + 50")
    """

    tool = AVAILABLE_TOOLS.get(tool_name)

    if tool is None:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}",
            "error_type": "unknown_tool"
        }

    if not isinstance(tool_input, dict):
        return {
            "success": False,
            "error": "Tool input must be a dictionary.",
            "error_type": "invalid_input"
        }

    try:
        result = tool(**tool_input)

        if not isinstance(result, dict):
            return {
                "success": False,
                "error": "Tool returned an invalid response.",
                "error_type": "invalid_response"
            }

        return result

    except Exception as error:
        return {
            "success": False,
            "error": str(error),
            "error_type": "tool_execution_error"
        }
