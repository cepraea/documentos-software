import { Given, When, Then } from '@cucumber/cucumber';
import { expect } from 'chai';
import { CarrinhoService } from '../src/carrinhoService';

let carrinho: CarrinhoService;

// O motor casa a frase e injeta "200" no parâmetro "valor"
Given('que o carrinho possui itens totalizando {int} reais', (valor: number) => {
  carrinho = new CarrinhoService();
  carrinho.definirSubtotal(valor);
});

// O motor casa a frase e injeta "PROMO10" no parâmetro "codigo"
When('o cliente aplica o cupom {string}', (codigo: string) => {
  carrinho.aplicarCupom(codigo);
});

// O motor verifica se o sistema produziu o comportamento esperado
Then('o valor final da compra deve ser {int} reais', (valorEsperado: number) => {
  expect(carrinho.calcularTotal()).to.equal(valorEsperado);
});