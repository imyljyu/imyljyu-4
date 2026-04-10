import streamlit as st
import sympy as sp

def generate_arithmetic_sequence(a, d, n):
    """등차수열 생성 함수"""
    return [a + i * d for i in range(n)]

def calculate_from_formula(formula, num_terms):
    """일반항 식으로부터 항 계산"""
    try:
        n = sp.Symbol('n')
        expr = sp.sympify(formula)
        terms = [float(expr.subs(n, i)) for i in range(1, num_terms + 1)]
        return terms
    except Exception as e:
        return None

st.title("고등학교 등차수열 수업 도우미")

tab1, tab2 = st.tabs(["등차수열 생성", "등차수열 항 계산"])

with tab1:
    st.header("첫째항과 공차로 등차수열 생성")
    st.write("첫째항과 공차를 입력하여 등차수열을 생성하세요.")
    
    a = st.number_input("첫째항 (a)", value=1, step=1, format="%d")
    d = st.number_input("공차 (d)", value=1, step=1, format="%d")
    n = st.number_input("생성할 항의 개수", min_value=1, value=10, step=1)
    
    if st.button("등차수열 생성"):
        seq = generate_arithmetic_sequence(a, d, n)
        seq = [int(x) for x in seq]
        st.success(f"등차수열: {seq}")
        general_expr = sp.sympify(f"{a} + (n-1)*{d}")
        general_latex = sp.latex(general_expr)
        st.latex(f"a_n = {general_latex}")

with tab2:
    st.header("일반항 식으로 항 계산")
    st.write("일반항 식을 입력하여 항을 계산하세요. (예: 3*n + 2)")
    
    formula = st.text_input("일반항 식 (n을 변수로 사용)", value="3*n + 2")
    num_terms = st.number_input("계산할 항의 개수", min_value=1, value=7, step=1)
    
    if st.button("항 계산"):
        terms = calculate_from_formula(formula, num_terms)
        if terms:
            if all(t.is_integer() for t in terms):
                terms = [int(t) for t in terms]
            st.success(f"항: {terms}")
        else:
            st.error("식 파싱 오류. 올바른 식을 입력하세요.")
