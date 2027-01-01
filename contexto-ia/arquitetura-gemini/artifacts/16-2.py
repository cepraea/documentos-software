from decimal import Decimal, ROUND_HALF_UP

class Carrinho:
    CUPONS_VALIDOS: dict[str, Decimal] = {
        "PROMO10": Decimal("0.10"),
        "BEMVINDO20": Decimal("0.20"),
    }

    def __init__(self) -> None:
        self._subtotal: Decimal = Decimal("0.00")
        self._percentual_desconto: Decimal = Decimal("0.00")

    def definir_subtotal(self, valor: Decimal | str | int | float) -> None:
        valor_decimal = Decimal(str(valor))
        if valor_decimal < 0:
            raise ValueError("O subtotal não pode ser negativo.")
        self._subtotal = valor_decimal

    def aplicar_cupom(self, codigo: str) -> None:
        codigo_normalizado = codigo.strip().upper()
        if codigo_normalizado not in self.CUPONS_VALIDOS:
            raise ValueError(f"Cupom inválido: {codigo}")
        self._percentual_desconto = self.CUPONS_VALIDOS[codigo_normalizado]

    def calcular_total(self) -> Decimal:
        fator = Decimal("1") - self._percentual_desconto
        total = self._subtotal * fator
        return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)