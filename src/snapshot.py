from playwright.sync_api import sync_playwright
from PIL import Image
import io

url = 'www.google.com'

class BrowserHandler:

  def __init__(self):
    # self._browser = sync_playwright().chromium.launch()
    pass

  def input(self, message):
    pass      

  def snapshot(self):
    with sync_playwright() as p:
      browser = p.chromium.launch()
      page = browser.new_page(viewport={'width': 1448, 'height': 1072})  # 你的螢幕解析度
      page.goto('http://localhost:8188')

      return page.screenshot(type='png')
 

if __name__ == '__main__':
  b = BrowserHandler()

  pbytes = b.snapshot()
  byte_stream = io.BytesIO(pbytes)


  try:
    image = Image.open(byte_stream)
    print(f"Image opened successfully, size: {image.size}, format: {image.format}")
  except Exception as e:
    print(f"Error opening image: {e}")    
  