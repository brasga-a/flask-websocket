import uuid
import qrcode

class Pix:
  def __init__(self):
    pass

  def create_payment(self, dir=""):
    # create the payment in financial institution
    bank_payment_id = uuid.uuid7()
    
    # qr code
    hash_payment = f'hash_payment_{bank_payment_id}' 

    # copy paste
    qr_code_image = qrcode.make(hash_payment)
    qr_code_image.save(f"{dir}static/images/qr_code_payment_{bank_payment_id}.png")

    return {
      "bank_payment_id": str(bank_payment_id),
      "qr_code_path": f"qr_code_payment_{bank_payment_id}"
    }