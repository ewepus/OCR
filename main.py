from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    lang='ru')

result = ocr.predict(
    input='C:/Users/ewepu/photo7.jpg')

for res in result:
    res.print()
    res.save_to_img("output")
    res.save_to_json("output")
