from flask import Flask, request

app = Flask(__name__)

def calculate_score(features):

    feature1 = features["feature1"]
    feature2 = features["feature2"]
    feature3 = features["feature3"]

    score = (
        feature1 * 0.5
        + feature2 * 0.3
        + feature3 * 0.2
    )

    return score


@app.route("/predict" , methods = ['POST'])
def predict():
    features = request.get_json()
    score = calculate_score(features)
    return {"score": score}

if __name__ == "__main__":
    app.run(port=5001)
