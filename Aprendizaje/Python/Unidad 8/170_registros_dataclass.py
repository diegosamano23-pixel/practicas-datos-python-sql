from dataclasses import dataclass, asdict

@dataclass
class Pedido:
    id_pedido: str
    cantidad: int
    prioritario: bool = False


if __name__ == "__main__":
    pedido_1 = Pedido(id_pedido="P101", cantidad=3)
    pedido_2 = Pedido(id_pedido="P102", cantidad=5, prioritario=True)

    print(pedido_1)
    print(pedido_2)
    total_cantidad = pedido_1.cantidad + pedido_2.cantidad
    print(f"Suma de cantidades: {total_cantidad}")
    print(f"Cantidad de pedido {pedido_1.id_pedido} es de: {pedido_1.cantidad}")
    pedido_1_dict = asdict(pedido_1)
    print(pedido_1_dict)
    print(f"Cantidad de pedido {pedido_1_dict["id_pedido"]} es de: {pedido_1_dict["cantidad"]}")
