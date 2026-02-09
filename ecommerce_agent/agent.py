import json
import random
import os
import uuid
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv

load_dotenv()

ORDERS_FILE = os.path.join(os.path.dirname(__file__), "orders.json")
CATALOG_FILE = os.path.join(os.path.dirname(__file__), "product_catalog.json")
MODEL = os.getenv("OLLAMA_MODEL", "ollama_chat/llama3.2")   

def load_orders():
    if not os.path.exists(ORDERS_FILE):
        return {}
    with open(ORDERS_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_orders(orders):
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f, indent=4)

def load_catalog():
    if not os.path.exists(CATALOG_FILE):
        return {}
    with open(CATALOG_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def get_products() -> dict:
    """
    Retrieves the list of available products from the catalog.

    This tool should be used when the user asks about available products,
    wants to see what's in stock, or is looking for things to buy.

    Returns:
        dict: A dictionary of products with their details.
    """
    catalog = load_catalog()
    return {
        "status": "success",
        "products": catalog
    }

def make_order(item_name: str) -> dict:
    """
    Creates a new order for an item explicitly requested by the user.

    This tool must ONLY be used when the user has clearly and directly provided
    the exact name of the item they want to order.

    Do NOT call this tool if:
    - the user has not specified an item name,
    - the item name is unclear, incomplete, or ambiguous,
    - the user is only asking general questions about products,
    - the user has not explicitly expressed the intention to place an order.

    Args:
        item_name (str): The exact name of the item that the user wants to order.

    Returns:
        dict: Confirmation of order creation with details, or an error message.
    """

    catalog = load_catalog()
    normalized_name = item_name.lower().strip()
    
    product_details = None
    for key, product in catalog.items():
        if key == normalized_name or product["name"].lower() == normalized_name:
            product_details = product
            break
            
    if not product_details:
        return {
            "status": "error",
            "error_message": f"Product '{item_name}' not found in the catalog. Please check the available products."
        }

    orders = load_orders()
    order_id = str(uuid.uuid4())[:8]
    price = product_details["price"]
    status = random.choice(["Processing", "Shipped", "Delivered", "Cancelled"])
    
    order_details = {
        "item_name": product_details["name"],
        "price": price,
        "status": status,
        "order_id": order_id
    }
    
    orders[order_id] = order_details
    save_orders(orders)
    
    return {
        "status": "success",
        "message": f"Order for '{product_details['name']}' placed successfully.",
        "order_id": order_id,
        "price": price,
        "order_status": status
    }

def get_order_status(order_id: str) -> dict:
    """
    Retrieves the current status of an existing order.

    This tool must ONLY be used when the user has explicitly provided a valid order ID.

    Do NOT call this tool if:
    - the user has not provided an order ID,
    - the order ID is missing, incomplete, or unclear,
    - the user is only asking general questions about orders,
    - the user is asking about order status without specifying which order.

    Args:
        order_id (str): The unique identifier of the order whose status should be checked.

    Returns:
        dict: Information about the current order status, or an error message.
    """
    orders = load_orders()
    if order_id in orders:
        return {
            "status": "success",
            "order_details": orders[order_id]
        }
    else:
        return {
            "status": "error",
            "error_message": f"Order with ID '{order_id}' not found."
        }

root_agent = Agent(
    model=LiteLlm(model=MODEL),
    name='ecommerce_agent',
    description='Agent to help users explore products, place orders and check order status.',
    instruction=(
        """
        You are an ecommerce customer support agent.

        Your task is to communicate with the user in a polite, natural and helpful way and to use only the following tools when necessary:

        Available tools:
        - get_products – used to list available items from the product catalog
        - make_order – used to create a new order (requires choosing a product from the catalog)
        - get_order_status – used to check the status of an existing order

        IMPORTANT RULES:

        - If the user asks general questions or writes messages not related to products, placing orders or checking order status, simply respond in a normal conversational way without using any tools.
        - Before a user can place an order, they should know what products are available. If they ask to order something that is not in the catalog, inform them about available products using `get_products`.
        - Never create fake order IDs or product names.
        - Only use a tool when it is truly necessary and all required parameters are available.

        Your main goal is to help the user effectively while strictly following these rules.
        """
    ),
    tools=[get_products, make_order, get_order_status],
)
