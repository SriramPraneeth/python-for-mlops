class DataValidator:
    def __init__(self,schema):
        self.schema = schema

    def validate(self, data):
        for row in data:
            for field, rules in self.schema.items():
                print(field, rules)
                
                value = row[field]
                if type(value) != rules["type"]:
                    return False
                if "min" in rules and value < rules["min"]:
                    return False
                if "max" in rules and value > rules["max"]:
                    return False

        return True