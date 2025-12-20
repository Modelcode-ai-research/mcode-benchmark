// Expression evaluation system

use crate::variant::Variant;
use std::collections::HashMap;

pub struct Eval {
    variables: HashMap<String, Variant>,
}

impl Eval {
    pub fn new() -> Self {
        Eval {
            variables: HashMap::new(),
        }
    }

    pub fn set(&mut self, name: &str, value: Variant) {
        self.variables.insert(name.to_string(), value);
    }

    pub fn get(&self, name: &str) -> Option<&Variant> {
        self.variables.get(name)
    }

    pub fn evaluate(&self, expression: &str) -> Result<Variant, String> {
        let tokens = tokenize(expression)?;
        evaluate_tokens(&tokens, &self.variables)
    }
}

#[derive(Debug, Clone, PartialEq)]
enum Token {
    Number(f64),
    String(String),
    Identifier(String),
    Operator(String),
    LeftParen,
    RightParen,
}

fn tokenize(expression: &str) -> Result<Vec<Token>, String> {
    let mut tokens = Vec::new();
    let mut chars = expression.chars().peekable();

    while let Some(&c) = chars.peek() {
        match c {
            ' ' | '\t' | '\n' => {
                chars.next();
            }
            '0'..='9' | '.' => {
                let mut num_str = String::new();
                while let Some(&c) = chars.peek() {
                    if c.is_ascii_digit() || c == '.' {
                        num_str.push(chars.next().unwrap());
                    } else {
                        break;
                    }
                }
                let num: f64 = num_str
                    .parse()
                    .map_err(|_| format!("Invalid number: {}", num_str))?;
                tokens.push(Token::Number(num));
            }
            '"' | '\'' => {
                let quote = chars.next().unwrap();
                let mut s = String::new();
                while let Some(&c) = chars.peek() {
                    if c == quote {
                        chars.next();
                        break;
                    } else if c == '\\' {
                        chars.next();
                        if let Some(&escaped) = chars.peek() {
                            s.push(match escaped {
                                'n' => '\n',
                                't' => '\t',
                                'r' => '\r',
                                _ => escaped,
                            });
                            chars.next();
                        }
                    } else {
                        s.push(chars.next().unwrap());
                    }
                }
                tokens.push(Token::String(s));
            }
            '(' => {
                chars.next();
                tokens.push(Token::LeftParen);
            }
            ')' => {
                chars.next();
                tokens.push(Token::RightParen);
            }
            '+' | '-' | '*' | '/' | '%' | '^' => {
                tokens.push(Token::Operator(chars.next().unwrap().to_string()));
            }
            '<' | '>' | '=' | '!' => {
                let mut op = chars.next().unwrap().to_string();
                if let Some(&next) = chars.peek() {
                    if next == '=' {
                        op.push(chars.next().unwrap());
                    }
                }
                tokens.push(Token::Operator(op));
            }
            'a'..='z' | 'A'..='Z' | '_' => {
                let mut ident = String::new();
                while let Some(&c) = chars.peek() {
                    if c.is_alphanumeric() || c == '_' || c == '.' {
                        ident.push(chars.next().unwrap());
                    } else {
                        break;
                    }
                }
                // Check for keyword operators
                match ident.to_lowercase().as_str() {
                    "and" | "or" | "xor" | "not" => {
                        tokens.push(Token::Operator(ident.to_lowercase()));
                    }
                    _ => {
                        tokens.push(Token::Identifier(ident));
                    }
                }
            }
            _ => {
                return Err(format!("Unexpected character: {}", c));
            }
        }
    }

    Ok(tokens)
}

fn evaluate_tokens(
    tokens: &[Token],
    variables: &HashMap<String, Variant>,
) -> Result<Variant, String> {
    if tokens.is_empty() {
        return Ok(Variant::default());
    }

    // Simple expression evaluator using shunting-yard algorithm
    let mut output: Vec<Variant> = Vec::new();
    let mut operators: Vec<&str> = Vec::new();

    let mut i = 0;
    while i < tokens.len() {
        match &tokens[i] {
            Token::Number(n) => {
                output.push(Variant::from(*n));
            }
            Token::String(s) => {
                output.push(Variant::from(s.as_str()));
            }
            Token::Identifier(name) => {
                if let Some(var) = variables.get(name) {
                    output.push(var.clone());
                } else {
                    // Unknown variable - treat as string
                    output.push(Variant::from(name.as_str()));
                }
            }
            Token::Operator(op) => {
                while !operators.is_empty() {
                    let top = operators.last().unwrap();
                    if *top != "(" && precedence(top) >= precedence(op) {
                        let top_op = operators.pop().unwrap();
                        apply_operator(&mut output, top_op)?;
                    } else {
                        break;
                    }
                }
                operators.push(op.as_str());
            }
            Token::LeftParen => {
                operators.push("(");
            }
            Token::RightParen => {
                while !operators.is_empty() && *operators.last().unwrap() != "(" {
                    let op = operators.pop().unwrap();
                    apply_operator(&mut output, op)?;
                }
                if operators.is_empty() {
                    return Err("Mismatched parentheses".to_string());
                }
                operators.pop(); // Remove "("
            }
        }
        i += 1;
    }

    while let Some(op) = operators.pop() {
        if op == "(" {
            return Err("Mismatched parentheses".to_string());
        }
        apply_operator(&mut output, op)?;
    }

    output.pop().ok_or_else(|| "Empty expression".to_string())
}

fn precedence(op: &str) -> i32 {
    match op {
        "or" => 1,
        "xor" => 2,
        "and" => 3,
        "not" => 4,
        "==" | "!=" | "<" | ">" | "<=" | ">=" | "~" | "!~" => 5,
        "+" | "-" => 6,
        "*" | "/" | "%" => 7,
        "^" => 8,
        _ => 0,
    }
}

fn apply_operator(output: &mut Vec<Variant>, op: &str) -> Result<(), String> {
    if op == "not" {
        // Unary operator
        if output.is_empty() {
            return Err("Not enough operands for 'not'".to_string());
        }
        let val = output.pop().unwrap();
        output.push(Variant::from(!val.get_bool()));
        return Ok(());
    }

    // Binary operators
    if output.len() < 2 {
        return Err(format!("Not enough operands for operator '{}'", op));
    }

    let right = output.pop().unwrap();
    let left = output.pop().unwrap();

    let result = match op {
        "+" => {
            if left.is_numeric() && right.is_numeric() {
                Variant::from(left.get_float() + right.get_float())
            } else {
                Variant::from(format!("{}{}", left.get_string(), right.get_string()).as_str())
            }
        }
        "-" => Variant::from(left.get_float() - right.get_float()),
        "*" => Variant::from(left.get_float() * right.get_float()),
        "/" => {
            let r = right.get_float();
            if r == 0.0 {
                return Err("Division by zero".to_string());
            }
            Variant::from(left.get_float() / r)
        }
        "%" => {
            let r = right.get_float();
            if r == 0.0 {
                return Err("Modulo by zero".to_string());
            }
            Variant::from(left.get_float() % r)
        }
        "^" => Variant::from(left.get_float().powf(right.get_float())),
        "==" => Variant::from(left == right),
        "!=" => Variant::from(left != right),
        "<" => Variant::from(left.get_float() < right.get_float()),
        ">" => Variant::from(left.get_float() > right.get_float()),
        "<=" => Variant::from(left.get_float() <= right.get_float()),
        ">=" => Variant::from(left.get_float() >= right.get_float()),
        "and" => Variant::from(left.get_bool() && right.get_bool()),
        "or" => Variant::from(left.get_bool() || right.get_bool()),
        "xor" => Variant::from(left.get_bool() ^ right.get_bool()),
        "~" => {
            // Regex match
            if let Ok(re) = regex::Regex::new(&right.get_string()) {
                Variant::from(re.is_match(&left.get_string()))
            } else {
                Variant::from(false)
            }
        }
        "!~" => {
            // Regex non-match
            if let Ok(re) = regex::Regex::new(&right.get_string()) {
                Variant::from(!re.is_match(&left.get_string()))
            } else {
                Variant::from(true)
            }
        }
        _ => return Err(format!("Unknown operator: {}", op)),
    };

    output.push(result);
    Ok(())
}

impl Default for Eval {
    fn default() -> Self {
        Self::new()
    }
}
