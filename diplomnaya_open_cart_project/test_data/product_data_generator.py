from faker import Faker
from faker.providers import DynamicProvider


product_name_provider = DynamicProvider(
    provider_name="product_name",
    elements=["Smartphone", "Telephone", "TV", "Multipleer", "SV-pech"]
)

product_model_provider = DynamicProvider(
    provider_name="product_model",
    elements=["u-1125", "dh-15", "new_model", "NR-755", "model-31"]
)

product_seo_provider = DynamicProvider(
    provider_name="product_seo",
    elements=["seo", "S-125", "E45", "SEO-78", "E56"]
)

fake = Faker()

fake.add_provider(product_name_provider)
fake.add_provider(product_model_provider)
fake.add_provider(product_seo_provider)


class ProductData:
    def __init__(self):
        self.product_name = fake.product_name()
        self.model = fake.product_model()
        self.seo = fake.product_seo()
