import sys
sys.path.append("../")  # Adiciona o diretório pai ao caminho de importação

import pytest
import os

from payments.pix import Pix

def test_create_payment_pix():
    pix = Pix()
    data_payment_pix = pix.create_payment(dir="../")  # Passa o diretório pai para salvar a imagem

    print(data_payment_pix)

    assert "bank_payment_id" in data_payment_pix
    assert "qr_code_path" in data_payment_pix

    qr_code_path = data_payment_pix["qr_code_path"]
    assert os.path.isfile(f"../static/images/{qr_code_path}.png")