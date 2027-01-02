from behave import given, when, then

@given('que tenho o número {num:d}')
def step_impl(context, num):
    context.numero = num

@when('somo com {num:d}')
def step_impl(context, num):
    context.resultado = context.numero + num

@then('o resultado deve ser {esperado:d}')
def step_impl(context, esperado):
    assert context.resultado == esperado