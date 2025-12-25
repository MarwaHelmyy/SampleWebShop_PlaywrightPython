import os
import time

from playwright.sync_api import Page
from pypdf import PdfReader


class CheckoutPage():

    def __init__(self, page: Page):
        self.page = page

    def checkout_billingAddress(self, countryname, city, address, zip, phone):
        self.page.wait_for_timeout(2000)
        if (self.page.locator("#BillingNewAddress_FirstName")).is_visible():
            self.page.locator("#BillingNewAddress_CountryId").select_option(label=countryname)
            self.page.locator("#BillingNewAddress_City").fill(city)
            self.page.locator("#BillingNewAddress_Address1").fill(address)
            self.page.locator("#BillingNewAddress_ZipPostalCode").fill(zip)
            self.page.locator("#BillingNewAddress_PhoneNumber").fill(phone)
            self.page.locator('input[type="button"][value="Continue"][onclick="Billing.save()"]').click()
        else:
            self.page.locator("#billing-address-select").select_option("New Address")
            self.page.locator("#BillingNewAddress_CountryId").select_option(label=countryname)
            self.page.locator("#BillingNewAddress_City").fill(city)
            self.page.locator("#BillingNewAddress_Address1").fill(address)
            self.page.locator("#BillingNewAddress_ZipPostalCode").fill(zip)
            self.page.locator("#BillingNewAddress_PhoneNumber").fill(phone)
            self.page.locator('input[type="button"][value="Continue"][onclick="Billing.save()"]').click()

    def checkout_shippingAddress(self):
        self.page.locator('input[type="button"][value="Continue"][onclick="Shipping.save()"]').click()

    def checkout_shippingMethod(self):
        self.page.locator('input[type="button"][value="Continue"][onclick="ShippingMethod.save()"]').click()

    def checkout_paymentMethod(self):
        self.page.locator('input[type="button"][value="Continue"][onclick="PaymentMethod.save()"]').click()

    def checkout_paymentInformation(self):
        self.page.locator('input[type="button"][value="Continue"][onclick="PaymentInfo.save()"]').click()

    def confirmOrder(self):
        self.page.locator('input[type="button"][value="Confirm"][onclick="ConfirmOrder.save()"]').click()

    def resultMessage(self):
        self.page.wait_for_timeout(2000)
        return self.page.locator(".title strong")

    def navigate_to_invoice(self):
        order_id = self.page.locator(".details").inner_text().split(":")[1].split()[0]
        self.page.locator("ul[class='details'] a").click()
        self.page.wait_for_timeout(2000)
        return order_id

    def order_id_informationOrder(self, order_id):
        order_id_informationOrder = self.page.locator(".order-number").inner_text().split("#")[1]
        assert order_id_informationOrder == order_id

    download_dir = r"C:\Users\mahelmy\Downloads"
    file_prefix = "order_"

    def get_latest_downloaded_pdf(self):
        pdf_files = [
            os.path.join(self.download_dir, f)
            for f in os.listdir(self.download_dir)
            if f.lower().endswith(".pdf") and f.startswith(self.file_prefix)
        ]
        if not pdf_files:
            return None
        # Get most recently modified PDF / Last item added
        self.latest_pdf = max(pdf_files, key=os.path.getmtime)
        return self.latest_pdf

    def verify_pdf_download(self):
        with self.page.expect_download() as download_info:
            self.page.click(".pdf-order-button")

        download = download_info.value
        # Save file to desired directory
        download_path = os.path.join(self.download_dir, download.suggested_filename)
        download.save_as(download_path)

        time.sleep(1)
        latest_pdf = self.get_latest_downloaded_pdf()

        if latest_pdf:
            # basename -- Just the name, not address
            print(f"✅ PDF is downloaded successfully: {os.path.basename(latest_pdf)}")
        else:
            print(f"❌ PDF not found with prefix: {self.file_prefix}")

    def pdf_content(self, print_pages=True):
        # Open PDF
        reader = PdfReader(self.latest_pdf)
        # Creates an empty string to store all text
        full_text = ""

        # Loops through every page in the PDF / enumerate -- > A Python function that lets you loop with an index
        # i = page number , page = page's data
        for i, page in enumerate(reader.pages, start=1):
            # Prevents errors if extract_text() returns None
            text = page.extract_text() or ""
            full_text += text

            if print_pages:
                print(f"Page {i}:\n{text}\n")

        return full_text
