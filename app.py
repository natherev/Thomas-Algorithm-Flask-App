from flask import Flask, render_template, request

app = Flask(__name__)

def thomas_algorithm(a,b,c,d):

    n=len(d)

    cp=[0]*n
    dp=[0]*n
    x=[0]*n

    cp[0]=c[0]/b[0]
    dp[0]=d[0]/b[0]

    for i in range(1,n):

        denominator=b[i]-a[i]*cp[i-1]

        if i<n-1:
            cp[i]=c[i]/denominator

        dp[i]=(d[i]-a[i]*dp[i-1])/denominator

    x[n-1]=dp[n-1]

    for i in range(n-2,-1,-1):
        x[i]=dp[i]-cp[i]*x[i+1]

    return x


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/examples")
def examples():
    return render_template("examples.html")


@app.route("/calculator", methods=["GET","POST"])
def calculator():

    result = None
    error = None

    if request.method == "POST":

        a_input = request.form["a"].strip()
        b_input = request.form["b"].strip()
        c_input = request.form["c"].strip()
        d_input = request.form["d"].strip()

        # Check if any field is empty
        if not a_input or not b_input or not c_input or not d_input:

            error = "Please enter all values first and try again."

        else:

            try:

                a = list(map(float, a_input.split(",")))
                b = list(map(float, b_input.split(",")))
                c = list(map(float, c_input.split(",")))
                d = list(map(float, d_input.split(",")))

                result = thomas_algorithm(a,b,c,d)

                # round every answer to 2 decimals
                result = [round(x,2) for x in result]

            except ValueError:

                error = "Invalid input. Use numbers separated by commas only."

    return render_template(
        "calculator.html",
        result=result,
        error=error
    )


if __name__=="__main__":
    app.run(debug=True)