# 四则运算计算器

## 题目

实现一个简单的四则运算计算器

请实现一个简单的四则运算计算器，支持加减乘除和括号，输入的表达式中只包含非负整数、加减乘除和括号，请输出表达式的计算结果。
输入格式：

一行字符串，表示表达式，其中只包含非负整数、加减乘除和括号，不包含空格。
输出格式：

一个整数，表示表达式的计算结果。

除法按整数运算，结果向零截断。表达式合法，不含除零；括号使用圆括号。

## 题解

### 思路
把计算器分成三层函数，直接用调用关系表达优先级：表达式读取加减，项读取乘除，因子读取整数、正负号或括号里的表达式。

例如2+3*4，表达式先拿到2；读到加号后，请“项”算完3*4，得到12，再相加为14。遇到(2+3)*4时，因子先递归算括号，得到5，再把它交给乘法层。

每层都把当前结果记为累计值，从左到右消化同一级运算。例如8/4/2应算成(8/4)/2，结果为1。解析完一层时，只停在交给外层处理的符号上，避免跳过右括号或重复消费字符。

整数除法按C++规则向0截断；中间结果使用long long，实现适用于运算结果在该范围内且除数非0的输入。长度为L的表达式每个字符只被有限次处理，时间O(L)，递归空间O(H)，H为括号与一元运算的嵌套深度。

#### C++

```cpp
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

class ParserTechGuide {
    string s;
    size_t pos = 0;
    long long factorTechGuide() {
        if (s[pos] == '+' || s[pos] == '-') {
            char sign = s[pos++];
            long long value = factorTechGuide();
            return sign == '-' ? -value : value;
        }
        if (s[pos] == '(') {
            ++pos;
            long long value = expressionTechGuide();
            ++pos;
            return value;
        }
        long long value = 0;
        while (pos < s.size() && isdigit(static_cast<unsigned char>(s[pos])))
            value = value * 10 + (s[pos++] - '0');
        return value;
    }
    long long termTechGuide() {
        long long value = factorTechGuide();
        while (pos < s.size() && (s[pos] == '*' || s[pos] == '/')) {
            char op = s[pos++];
            long long right = factorTechGuide();
            value = op == '*' ? value * right : value / right;
        }
        return value;
    }
public:
    explicit ParserTechGuide(string input) : s(input) {}
    long long expressionTechGuide() {
        long long value = termTechGuide();
        while (pos < s.size() && (s[pos] == '+' || s[pos] == '-')) {
            char op = s[pos++];
            long long right = termTechGuide();
            value = op == '+' ? value + right : value - right;
        }
        return value;
    }
};
int main() {
    string expression;
    cin >> expression;
    ParserTechGuide parser(expression);
    cout << parser.expressionTechGuide() << '\n';
}
```
