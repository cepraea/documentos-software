from decimal import Decimal
from behave import given, when, then
from src.carrinho import Carrinho

def _para_decimal(valor: str) -> Decimal:
    return Decimal(valor.replace(",", "."))

@given("que o carrinho possui itens totalizando {subtotal} reais")
def step_definir_subtotal(context, subtotal: str) -> None:
    context.carrinho = Carrinho()
    context.erro = None
    context.carrinho.definir_subtotal(_para_decimal(subtotal))

@when('o cliente aplica o cupom "{codigo}"')
def step_aplicar_cupom(context, codigo: str) -> None:
    try:
        context.carrinho.aplicar_cupom(codigo)
    except ValueError as exc:
        context.erro = exc

@then("o valor final da compra deve ser {valor_esperado} reais")
def step_validar_total(context, valor_esperado: str) -> None:
    esperado = _para_decimal(valor_esperado)
    obtido = context.carrinho.calcular_total()
    assert obtido == esperado, f"Esperado {esperado}, mas obtido {obtido}"

@then('deve ocorrer o erro "{mensagem_esperada}"')
def step_validar_erro(context, mensagem_esperada: str) -> None:
    assert context.erro is not None, "Era esperado um erro, mas nenhum ocorreu."
    assert str(context.erro) == mensagem_esperada, (
        f"Mensagem esperada: '{mensagem_esperada}', obtida: '{context.erro}'"
    )