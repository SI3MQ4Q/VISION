from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def accueil():

    if request.method == "POST":


            ip = request.remote_addr

            with open("demonstration.txt", "a") as f:
                f.write(ip + "\n")


    return "Serveur Flask fonctionne !"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)