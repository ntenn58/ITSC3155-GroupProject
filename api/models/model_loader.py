from ..dependencies.database import Base, engine
from . import orders, order_details, recipes, resources, sandwiches
from . import user, menu_item, order, order_item


def index():
    Base.metadata.create_all(engine)