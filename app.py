## extract the username from the given url##
def extract_user(url):
    url = url.rstrip("/")
    username = url.split("/")[-1]
    return username
## you need to extract the user name from the given 
url = input("Enter Instagram URL: ")
username = extract_user(url)

print("Username:", username)

