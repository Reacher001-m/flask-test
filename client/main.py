import requests
import re

def main():
    while(True):
        expression=input("数式を入力してください>>")
        try:
            input_dic = parse_expression(expression)
        except ValueError as e:
            print("入力エラー：", e)
            continue
        response = requests.post(
            'http://127.0.0.1:5000/api/calc',
            json=input_dic
        )
        res_json = response.json()
        if response.status_code == 200:
            result = res_json["result"]
            print("計算結果：", result)
        else:
            print("エラー：", res_json["error"])
        flag = input("続けて使用しますか？(y/n)")
        if(flag == 'y' or flag == 'Y'):
            continue
        else:
            break
        
    
def parse_expression(expression):
    tokens = re.findall(r'sqrt|\d+(?:\.\d+)?|\*\*|[+\-*/()]', expression)
    if not re.fullmatch(r'(?:[0-9+\-*/. ]|sqrt\(\d+(?:\.\d+)?\))+', expression):
        raise ValueError("使用できない文字または数式が含まれています")
    numbers = []
    operators = []
    unary = []
    unary_op = "" 
    
    #enumerate() を使うと、要素とインデックスを同時に取得できる
    for i,token in enumerate(tokens):
        if token == '-' and (i == 0 or tokens[i-1] in ["+", "-", "*", "/", "**"]):
            unary_op="neg"
        elif token in ["+", "-", "*", "/", "**"]:
            operators.append(token)
        elif token=="sqrt":
            unary_op = "sqrt"
        elif token in ["(",")"]:
            continue
        else:
            numbers.append(float(token))
            unary.append(unary_op)
            unary_op = ""

    return{
        "numbers": numbers,
        "operators": operators,
        "unary": unary 
    }

if __name__=='__main__':
    main()