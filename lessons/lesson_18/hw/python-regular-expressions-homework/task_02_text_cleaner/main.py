import re


text = """
    Hello       World!!!
    Python     is      awesome.
    Contact: test@gmail.com
    Another email: admin@example.com
    Price: 1000 UAH
    Discount: 25%"""


def clear_text(text: str) -> str:
    """Formats text according to criteria, prints it and returns it"""
    email_regex = re.compile(r"[A-Za-z0-9]+@[\w]+\.[\w]+")
    emails = re.findall(email_regex, text)
    numbers = re.findall(r"\d+", text)

    # Replace tabs and spaces
    formatted_text = re.sub(r" {2,}|\t", " ", text)
    # Replace extra exlamation marks
    formatted_text = re.sub(r"!{2,}", "!", formatted_text)
    # Replace email with [EMAIL HIDDEN]
    formatted_text = re.sub(email_regex, "[EMAIL HIDDEN]", formatted_text)
    # Splits into lines
    lines = re.split(r"\n", formatted_text)
    lines = [line.strip() for line in lines if line.strip()]
    # Join back
    formatted_text = "\n".join(lines)

    
    print("Emails found:", emails)
    print("Numbers found:", numbers)
    print("\nCleaned text:")
    print(formatted_text)

    return formatted_text


clear_text(text)