from flask import Flask, jsonify, request
import math

app = Flask(__name__)

def calculate(numbers, operators, unary):
    i=0
    j=len(operators)-1
    
    for k in range(len(numbers)):
        if unary[k] == "sqrt":
            numbers[k]=math.sqrt(numbers[k])
        elif unary[k] == "neg":
            numbers[k]*=-1
    
    while j >= 0:
        if operators[j] == "**":
            numbers[j] **= numbers[j+1]
            numbers.pop(j+1)
            operators.pop(j)
        j -= 1
        
    
    while i < len(operators):
        if operators[i] == "*":    
            numbers[i] *= numbers[i+1]
            numbers.pop(i+1)
            operators.pop(i)
        elif operators[i] == "/":
            numbers[i] /= numbers[i+1]
            numbers.pop(i+1)
            operators.pop(i)
        else:
            i += 1
    result = numbers[0]
    
    for i in range(len(operators)):
        if (operators[i]=='+'):
            result += numbers[i+1]
        elif (operators[i]=='-'):
            result -= numbers[i+1]
    return result

@app.route('/api/calc', methods=['POST'])
def post_test():
    data = request.get_json()
    numbers = data["numbers"]
    operators = data["operators"]
    unary = data["unary"]
    
    #入力時のエラーチェック
    if len(numbers) < 1 or len(numbers) > 10:
        return jsonify({"error": "数値は1個以上10個以下にしてください"}), 400
    if len(numbers) != len(operators)+1:
        return jsonify({"error": "数値と演算子の個数が一致していません"}), 400
    if len(numbers) != len(unary):
        return jsonify({"error": "数値と単項演算子の個数が一致していません"}), 400
    
    #未実装の演算子のエラー表記
    for op in operators:
        if op not in ["+", "-", "*", "/", "**"]:
            return jsonify({"error": "不当な演算子です"}), 400
    for un in unary:
        if un not in ["", "sqrt", "neg"]:
            return jsonify({"error": "不当な演算子です"}), 400
        
    #出力のエラーの表記
    try:
        output_dic={"result":calculate(numbers,operators,unary)}
        return jsonify(output_dic)
    except ZeroDivisionError:
        return jsonify({"error": "0で割ることはできません"}), 400
    except ValueError:
        return jsonify({"error": "負の数の平方根は計算できません"}), 400
    except OverflowError:
        return jsonify({"error": "数値が大きすぎます"}), 400

if __name__=="__main__":
    app.run()
    
