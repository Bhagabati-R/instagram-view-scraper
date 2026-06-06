# ## extract the username from the given url##
# def extract_user(url):
#     url = url.rstrip("/")
#     username = url.split("/")[-1]
#     return username
# ## you need to extract the user name from the given 
# url = input("Enter Instagram URL: ")
# username = extract_user(url)

# print("Username:", username)

# import instaloader

# L = instaloader.Instaloader()

# profile = instaloader.Profile.from_username(
#     L.context,
#     "natgeo"
# )

# print("Username:", profile.username)
# print("Followers:", profile.followers)
# print("Posts:", profile.mediacount)

import instaloader

try:
    L = instaloader.Instaloader()

    profile = instaloader.Profile.from_username(
        L.context,
        "instagram"
    )

    print("Username:", profile.username)
    print("Followers:", profile.followers)

except Exception as e:
    print("ERROR:")
    print(type(e))
    print(e)