from tools.database import (
    search_products,
    get_products,
    get_product_details
)


def normalize_text(text):
    """Normalize Persian and Arabic text for reliable matching."""

    replacements = {
        "ي": "ی",
        "ى": "ی",
        "ك": "ک",
        "ۀ": "ه",
        "ة": "ه",
        "\u200c": " ",
        "\u200f": "",
        "\u200e": "",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    text = text.replace("؟", " ")
    text = text.replace("!", " ")
    text = text.replace("،", " ")
    text = text.replace(".", " ")

    return " ".join(text.split()).strip()


def sales_agent(user_message):
    """
    Search products and generate reliable sales responses.
    """

    normalized_message = normalize_text(user_message)

    # تشخیص درخواست نمایش همه محصولات و قیمت‌ها
    all_products_keywords = [
        "چه محصولاتی دارید",
        "چه محصولاتی موجود دارید",
        "چه محصولاتی موجود است",
        "محصولات فروشگاه",
        "محصولات موجود فروشگاه",
        "محصولات موجود",
        "فهرست محصولات",
        "همه محصولات",
        "لیست محصولات",
        "تمام محصولات",
        "محصولات را معرفی کن",
        "محصولات فروشگاه را معرفی کن",
        "محصولات موجود را معرفی کن",
        "قیمت محصولات",
        "قیمت همه محصولات",
        "قیمت تمام محصولات",
        "قیمت کالاها",
        "قیمت همه کالاها",
        "قیمت تمام کالاها",
        "لیست قیمت",
        "فهرست قیمت",
        "جدول قیمت محصولات",
        "قیمت های محصولات",
        "قیمت اجناس",
        "قیمت های فروشگاه",
        "محصولات و قیمت",
        "محصولات همراه با قیمت",
        "محصولات با قیمت",
    ]

    # تشخیص دسته‌بندی محصول
    categories = {
        "cosmetic": [
            "آرایشی",
            "محصول آرایشی",
            "محصولات آرایشی",
        ],
        "hygiene": [
            "بهداشتی",
            "محصول بهداشتی",
            "محصولات بهداشتی",
        ],
        "food": [
            "خوراکی",
            "غذایی",
            "محصول خوراکی",
            "محصولات خوراکی",
        ],
    }

    # تشخیص درخواست جزئیات محصول
    detail_keywords = {
        "ingredients": [
            "ترکیبات",
            "مواد تشکیل دهنده",
        ],
        "usage_instructions": [
            "روش مصرف",
            "نحوه مصرف",
            "چطور استفاده",
        ],
        "allergens": [
            "آلرژن",
            "حساسیت زا",
            "مواد حساسیت زا",
        ],
        "expiry_date": [
            "تاریخ انقضا",
            "تاریخ مصرف",
            "انقضا",
        ],
    }

    requested_detail = None

    for detail, keywords in detail_keywords.items():
        if any(
            normalize_text(keyword) in normalized_message
            for keyword in keywords
        ):
            requested_detail = detail
            break

    # پاسخ به سؤال‌های جزئیات محصول
    if requested_detail:

        products = [
            product
            for product in get_products()
            if normalize_text(product["name"]) in normalized_message
        ]

        if not products:
            return (
                "نام محصول موردنظر را متوجه نشدم. "
                "لطفاً نام محصول را دقیق‌تر بفرمایید."
            )

        if len(products) > 1:
            names = "، ".join(
                product["name"] for product in products
            )

            return (
                f"چند محصول پیدا کردم: {names}\n"
                "لطفاً نام محصول موردنظر را مشخص کنید."
            )

        product = get_product_details(products[0]["name"])

        if not product:
            return "اطلاعات محصول در دیتابیس پیدا نشد."

        detail_labels = {
            "ingredients": "ترکیبات",
            "usage_instructions": "روش مصرف",
            "allergens": "آلرژن‌ها",
            "expiry_date": "تاریخ انقضا",
        }

        detail_value = product.get(requested_detail)

        if not detail_value:
            return (
                f"اطلاعات {detail_labels[requested_detail]} "
                f"برای محصول «{product['name']}» "
                "در دیتابیس ثبت نشده است."
            )

        return (
            f"{detail_labels[requested_detail]} "
            f"محصول «{product['name']}»:\n"
            f"{detail_value}"
        )

    # تشخیص دسته‌بندی محصول
    selected_category = None

    for category, keywords in categories.items():
        if any(
            normalize_text(keyword) in normalized_message
            for keyword in keywords
        ):
            selected_category = category
            break

    # نمایش محصولات یک دسته‌بندی مشخص
    if selected_category:
        products = get_products(category=selected_category)

        available_products = [
            product for product in products
            if product["stock_quantity"] > 0
        ]

        if not available_products:
            return (
                "در این دسته‌بندی فعلاً محصول موجودی نداریم."
            )

        response = "محصولات موجود این دسته‌بندی:\n"

        for product in available_products:
            response += (
                f"\n- {product['name']}"
                f" | برند: {product['brand'] or 'ثبت نشده'}"
                f" | قیمت: {product['price']:,.0f}"
                f" | موجودی: {product['stock_quantity']} عدد"
            )

        return response

    # تشخیص درخواست نمایش تمام محصولات موجود
    is_all_products_request = any(
        normalize_text(keyword) in normalized_message
        for keyword in all_products_keywords
    )

    if is_all_products_request:
        products = get_products()

        available_products = [
            product for product in products
            if product["stock_quantity"] > 0
        ]

        if not available_products:
            return (
                "در حال حاضر محصول موجودی در فروشگاه نداریم."
            )

        response = "محصولات موجود فروشگاه:\n"

        for product in available_products:
            response += (
                f"\n- {product['name']}"
                f" | برند: {product['brand'] or 'ثبت نشده'}"
                f" | قیمت: {product['price']:,.0f}"
                f" | موجودی: {product['stock_quantity']} عدد"
            )

        return response

    # جست‌وجوی عادی محصول
    products = search_products(user_message)

    if not products:
        return (
            "متأسفانه محصولی مطابق درخواست شما در فهرست "
            "محصولات فروشگاه پیدا نکردم. "
            "می‌توانید نام محصول یا برند موردنظرتان را دقیق‌تر بفرمایید؟"
        )

    available_products = [
        product for product in products
        if product["stock_quantity"] > 0
    ]

    if not available_products:
        names = "، ".join(
            product["name"] for product in products
        )

        return (
            f"محصول {names} در فهرست فروشگاه ثبت شده، "
            "اما در حال حاضر موجودی آن صفر است."
        )

    if len(available_products) == 1:
        product = available_products[0]

        response = (
            f"بله، محصول «{product['name']}» در فروشگاه موجود است.\n"
            f"برند: {product['brand'] or 'ثبت نشده'}\n"
            f"قیمت: {product['price']:,.0f}\n"
            f"موجودی: {product['stock_quantity']} عدد"
        )

        if product["description"]:
            response += (
                f"\nتوضیحات: {product['description']}"
            )

        return response

    response = "محصولات زیر در فروشگاه موجود هستند:\n"

    for product in available_products:
        response += (
            f"\n- {product['name']}"
            f" | قیمت: {product['price']:,.0f}"
            f" | موجودی: {product['stock_quantity']} عدد"
        )

    return response