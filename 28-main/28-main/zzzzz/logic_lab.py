
import itertools
def logic_and(a, b): return a and b
def logic_or(a, b): return a or b
def logic_not(a): return not a
def logic_implication(a, b): return (not a) or b 
def logic_equivalence(a, b): return a == b


def build_truth_table(expression_func, num_vars=2):
    print(f"\n--- Таблица истинности для {expression_func.__name__} ---")
    

    inputs = list(itertools.product([True, False], repeat=num_vars))
    

    header = [f"Var{i+1}" for i in range(num_vars)] + ["Result"]
    print("\t".join(header))
    
    results = []
    
    for row in inputs:
        res = expression_func(*row)
        results.append(res)

        row_str = "\t".join(["1" if x else "0" for x in row])
        res_str = "1" if res else "0"
        print(f"{row_str}\t{res_str}")
        
    return results


def analyze_expression(results):
    if all(results):
        return "Тавтология (всегда истинно)"
    elif not any(results):
        return "Противоречие (всегда ложно)"
    else:
        return "Выполнимое выражение (может быть и истинным, и ложным)"


if __name__ == "__main__":

    def complex_expression(a, b):
        impl = logic_implication(a, b)
        manual_impl = logic_or(logic_not(a), b)
        return logic_equivalence(impl, manual_impl)

    results = build_truth_table(complex_expression, num_vars=2)
    print(f"Результат анализа: {analyze_expression(results)}")
    
    results_and = build_truth_table(logic_and, num_vars=2)
    print(f"Результат анализа AND: {analyze_expression(results_and)}")