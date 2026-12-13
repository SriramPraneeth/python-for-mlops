def display_details(**kwargs):
    print(kwargs)
    for key, value in kwargs.items():
        print(f"{key:<20}: {value}")


display_details(host="localhost",
    port=8080,
    database="claims_db",
    debug=True,
    max_connections=100)