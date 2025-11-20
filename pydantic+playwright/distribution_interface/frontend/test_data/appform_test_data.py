from enum import Enum

WRONG_NUM = "0000"
FORM_TYPES_LEN_WO_IP = 3
NALOG_RU_LINK = "https://service.nalog.ru/zpufl/?t=1599639080550"
PFRF_LINK = "https://es.pfrf.ru/services/"


class FirstStepData(Enum):
    RU = dict(
        title="Анкета партнера",
        subtitle="Тип вашего бизнеса, а также страна, в которой вы его ведёте, влияют на то, какие данные"
        " понадобятся нам для составления договора. Укажите их, чтобы продолжить заполнение анкеты.",
        form_type_title="Тип сотрудничества",
        individual="Физическое лицо",
        legal="Юридическое лицо или индивидуальный предприниматель",
        country_selector_title="Страна гражданства",
        no_country_in_list="Моей страны нет в списке",
        start="Начать",
        resident_description="Как только договор будет заключен, мы сообщим об этом Пенсионному фонду. "
        "Советуем узнать заранее, повлияет ли это\nна выплату вам каких-либо пособий от СФР. "
        "Также мы не сможем заключить с вами договор, если вам ещё нет 18.",
        wrong_form_type_title="Не все сервисы работают с таким типом партнеров",
        supported_services="Можно заключить договор с сервисами: {services}.",
        unsupported_services="Нельзя заключить договор с сервисами: {services}.",
        buttons=["Продолжить", "Поменять тип сотрудничества"],
    )
    EN = dict(
        title="Partner form",
        subtitle="The type of business you run, as well as the country in which you operate it, "
        "affect what data we need to draw up the contract. P"
        "rovide this information to continue filling out the application.",
        form_type_title="Cooperation type",
        individual="Individual",
        legal="Legal entity or Individual entrepreneur",
        country_selector_title="Country of citizenship",
        no_country_in_list="My country is not in the list",
        start="Start",
        resident_description="As soon as you start earning money as our partner, the Pension Fund will "
        "be notified. Find out ahead of time if this will affect\nany benefits you receive from the Pension"
        " Fund of Russia. Also note that we will not be able to finalize a contract "
        "if you are under 18 years of age.",
        wrong_form_type_title="Not all services work with this type of partner",
        supported_services="You can sign a contract with these services: {services}.",
        unsupported_services="You can’t sign a contract with these services: {services}.",
        buttons=["Continue", "Change the type of collaboration"],
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.form_type_title = self.result["form_type_title"]
        self.individual = self.result["individual"]
        self.legal = self.result["legal"]
        self.country_selector_title = self.result["country_selector_title"]
        self.no_country_in_list = self.result["no_country_in_list"]
        self.start = self.result["start"]
        self.resident_description = self.result["resident_description"]
        self.wrong_form_type_title = self.result["wrong_form_type_title"]
        self.supported_services = self.result["supported_services"]
        self.unsupported_services = self.result["unsupported_services"]
        self.buttons = self.result["buttons"]


class PersonalStepData(Enum):
    RU = dict(
        title="Персональные данные",
        subtitle="Для составления договора нам нужны ваши паспортные данные.",
        prefilled="Для составления договора нам нужны ваши паспортные данные. "
        "Часть данных вы уже предоставили нам при заполнении формы для маркировки рекламы.",
        labels=[
            "Фамилия",
            "Имя",
            "Отчество (при наличии в\xa0паспорте)",
            "Дата рождения",
            "Серия и\xa0номер паспорта",
            "Кем выдан",
            "Дата выдачи",
            "Код подразделения",
            "Адрес регистрации",
        ],
        continue_="Продолжить",
        back="Назад",
        required_field="Обязательное поле.",
        wrong_date="Недопустимый формат даты. Попробуйте один из следующих: "
        "DD-MM-YYYY, DD.MM.YYYY, DD/MM/YYYY, YYYY-MM-DD, YYYY.MM.DD, YYYY/MM/DD.",
        wrong_bday="Некорректная дата рождения: вы должны быть совершеннолетним.",
        wrong_passport="Некорректный номер паспорта.",
        no_inn_title="Не нашли ваш ИНН",
        no_inn_subtitle="В базе Федеральной Налоговой Службы мы не нашли ИНН, привязанный к вашим паспортным данным. "
        "Проверьте их ещё раз. Или получите идентификационный номер налогоплательщика на сайте ФНС, "
        "если у вас его до сих пор не было.",
        recheck_data="Перепроверить паспортные данные",
        get_inn="Получить ИНН",
    )
    EN = dict(
        title="Personal data",
        subtitle="To draw up an agreement, we need your passport data.",
        prefilled="To draw up an agreement, we need your passport data. "
        "Some of the data you have already provided to us when filling out the form for marking ads.",
        labels=[
            "Last name",
            "Name",
            "Patronymic or\xa0middle name (if\xa0shown in\xa0your passport)",
            "Date of\xa0birth",
            "Passport series and number",
            "By\xa0whom",
            "Date of\xa0issue",
            "Department code",
            "Registered address",
        ],
        continue_="Continue",
        back="Back",
        required_field="The field is required.",
        wrong_date="The date has an unexpected format. These ones are accepted: "
        "DD-MM-YYYY, DD.MM.YYYY, DD/MM/YYYY, YYYY-MM-DD, YYYY.MM.DD, YYYY/MM/DD.",
        wrong_bday="Unacceptable birth date: you must be of legal age.",
        wrong_passport="Invalid passport number.",
        no_inn_title="Your INN was not found",
        no_inn_subtitle="We did not find a linked TIN associated with your passport data in the database of the "
        "Federal Tax Service. Check your passport data. If you don’t have a TIN yet, request one on "
        "the Federal Tax Service website.",
        recheck_data="Review passport data",
        get_inn="Get TIN",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.prefilled = self.result["prefilled"]
        self.labels = self.result["labels"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]
        self.required_field = self.result["required_field"]
        self.wrong_date = self.result["wrong_date"]
        self.wrong_bday = self.result["wrong_bday"]
        self.wrong_passport = self.result["wrong_passport"]
        self.no_inn_title = self.result["no_inn_title"]
        self.no_inn_subtitle = self.result["no_inn_subtitle"]
        self.recheck_data = self.result["recheck_data"]
        self.get_inn = self.result["get_inn"]


class SnilsStepData(Enum):
    RU = dict(
        title="СНИЛС",
        subtitle="Также нужен номер вашего СНИЛС. "
        "СНИЛС — это уникальный номер лицевого счёта, который выдают каждому человеку в пенсионном фонде.",
        snils_label="Номер СНИЛС",
        find_your_snils="Узнать свой СНИЛС на сайте СФР",
        continue_="Продолжить",
        back="Назад",
        required_field="Обязательное поле.",
        incorrect_snils="Некорректный СНИЛС.",
    )
    EN = dict(
        title="Pension insurance number",
        subtitle="We also need your SNILS number. "
        "SNILS is a unique personal account number assigned to each individual by the Pension Fund.",
        snils_label="SNILS number",
        find_your_snils="Find your SNILS on the Pension Fund of Russia site",
        continue_="Continue",
        back="Back",
        required_field="The field is required.",
        incorrect_snils="Invalid SNILS.",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.snils_label = self.result["snils_label"]
        self.find_your_snils = self.result["find_your_snils"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]
        self.required_field = self.result["required_field"]
        self.incorrect_snils = self.result["incorrect_snils"]


class PaymentDetailsStepData(Enum):
    RU = dict(
        title="Платёжные данные",
        subtitle="Введите реквизиты банковского счёта, на который хотели бы получать вознаграждение. У вашей "
        "банковской карты также есть свой номер счёта и его реквизиты. Их можно узнать в вашем банке. "
        "Но при этом мы не можем переводить деньги на электронные кошельки и виртуальные карты, "
        "имейте это в виду.",
        subtitle_non_res="Мы переводим партнерское вознаграждение на банковский счет, для этого нам нужны его "
        "реквизиты. Если у вас есть банковская карта, проверьте в своем банке реквизиты счета, "
        "к которому она привязана — по этим реквизитам мы отправим деньги прямо на вашу карту. "
        "Заполняйте данные на английском.",
        account_fields=[
            "БИК",
            "Название банка",
            "Корреспондентский счёт",
            "Расчётный счёт",
            "Адрес для отправки актов",
        ],
        currency="Валюта договора",
        currency_options=["Доллар США", "Евро"],
        payment_type_non_res="Тип банковского счета",
        payment_types_non_res=["IBAN", "Расчетный счет"],
        account_fields_non_res=["Расчетный счет", "SWIFT", "Название банка"],
        iban_fields=["IBAN", "SWIFT", "Название банка"],
        extra_field="Индекс",
        disabled_fileds=["Адрес для отправки актов"],
        disabled_fileds_non_res=["Название банка"],
        checkbox="Совпадает с адресом регистрации",
        continue_="Продолжить",
        back="Назад",
        required_field="Обязательное поле.",
        wrong_bic="Не удается найти банк по БИК.",
        wrong_iban="Некорректный IBAN.",
        wrong_swift="Некорректный SWIFT-код.",
        account_required_fields=["БИК", "Расчётный счёт"],
        account_non_res_required_fields=["Расчетный счет", "SWIFT"],
        iban_required_fields=["IBAN", "SWIFT"],
        bic="БИК",
        account="Расчётный счёт",
    )
    EN = dict(
        title="Payment data",
        subtitle="Enter the details of the bank account where you want to receive your earnings. Your bank card also"
        " has its own account number and routing information (you can get this information from your bank)."
        " We can not transfer money to electronic wallets and virtual cards, keep this in mind.",
        subtitle_non_res="We translate the partnership fee to the Bank account for this we need the details. If you"
        " have a Bank card, check your Bank account details to which it is linked — we will use "
        "these details to send money directly to your card. Fill in the data in English.",
        account_fields=[
            "BIC",
            "Bank name",
            "Correspondent account",
            "Settlement account",
            "Address for sending reports on compensation",
        ],
        currency="Currency of the contract",
        currency_options=["US Dollar", "Euro"],
        payment_type_non_res="The type of Bank account",
        payment_types_non_res=["IBAN", "Account"],
        account_fields_non_res=["Account", "SWIFT", "Bank name"],
        iban_fields=["IBAN", "SWIFT", "Bank name"],
        extra_field="Postcode",
        disabled_fileds=["Address for sending reports on compensation"],
        disabled_fileds_non_res=["Bank name"],
        checkbox="Matches the registration address",
        continue_="Continue",
        back="Back",
        required_field="The field is required.",
        wrong_bic="Couldn't find the bank by the BIC.",
        wrong_iban="Invalid IBAN.",
        wrong_swift="Invalid SWIFT code.",
        account_required_fields=["BIC", "Settlement account"],
        account_non_res_required_fields=["Account", "SWIFT"],
        iban_required_fields=["IBAN", "SWIFT"],
        bic="BIC",
        account="Settlement account",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.subtitle_non_res = self.result["subtitle_non_res"]
        self.account_fields = self.result["account_fields"]
        self.currency = self.result["currency"]
        self.currency_options = self.result["currency_options"]
        self.payment_type_non_res = self.result["payment_type_non_res"]
        self.payment_types_non_res = self.result["payment_types_non_res"]
        self.account_fields_non_res = self.result["account_fields_non_res"]
        self.iban_fields = self.result["iban_fields"]
        self.extra_field = self.result["extra_field"]
        self.checkbox = self.result["checkbox"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]
        self.required_field = self.result["required_field"]
        self.wrong_bic = self.result["wrong_bic"]
        self.account_required_fields = self.result["account_required_fields"]
        self.account_non_res_required_fields = self.result[
            "account_non_res_required_fields"
        ]
        self.iban_required_fields = self.result["iban_required_fields"]
        self.bic = self.result["bic"]
        self.account = self.result["account"]
        self.disabled_fileds = self.result["disabled_fileds"]
        self.disabled_fileds_non_res = self.result["disabled_fileds_non_res"]
        self.wrong_iban = self.result["wrong_iban"]
        self.wrong_swift = self.result["wrong_swift"]


class LegalEntityStepData(Enum):
    RU = dict(
        title="Реквизиты организации",
        subtitle="Для составления договора нам нужны реквизиты вашей организации.",
        subtitle_non_res="Для составления договора нам нужны реквизиты вашей организации. "
        "Пожалуйста, заполняйте поля на английском.",
        form_type="Организационно-правовая форма",
        form_options=["ООО", "АО", "ПАО", "ИП", "Прочее"],
        tax_form="Ставка НДС",
        tax_options=["Не облагается НДС", "5%", "7%", "20%"],
        inn="ИНН или ОГРН организации",
        non_res_fields=[
            "Полное наименование организации",
            "Основной регистрационный номер",
            "VAT-номер",
            "Адрес регистрации",
            "Индекс",
        ],
        document_scan="Документ о регистрации (фото или скан)",
        continue_="Продолжить",
        back="Назад",
        check_company_title="Ваша организация",
        check_company_subtitle="Если нет, проверьте ещё раз номера ИНН или ОГРН. Возможно, где-то есть ошибка.",
        check_company_buttons=[
            "Да, это моя организация",
            "Нет, это не моя организация",
        ],
        wrong_inn="Некорректный ОГРН/ОГРНИП/ИНН.",
    )
    EN = dict(
        title="Details of the organization",
        subtitle="To draw up an agreement, we need the account details of your organization.",
        subtitle_non_res="To draw up a contract, we need the details of your organization. "
        "Please fill in the fields in English.",
        form_type="Organizational and legal form",
        form_options=["LLC", "JSC", "PJSC", "Individual entrepreneur", "Other"],
        tax_form="VAT rate",
        tax_options=["Not subject to VAT", "5%", "7%", "20%"],
        inn="INN or OGRN of the organization",
        non_res_fields=[
            "Full name of the organization",
            "Number of registration/incorporation",
            "VAT-number",
            "Registered address",
            "Postcode",
        ],
        document_scan="Registration document (photo or scan)",
        continue_="Continue",
        back="Back",
        check_company_title="Is this your organization",
        check_company_subtitle="If this is your organization, go ahead. If the above is not your "
        "organization, you may have made a mistake in the INN or ORGN number. "
        "Go back and double-check the data you entered.",
        check_company_buttons=[
            "Yes, this is my organization",
            "No, this is not my organization",
        ],
        wrong_inn="Incorrect OGRN/OGRNIP/INN.",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.subtitle_non_res = self.result["subtitle_non_res"]
        self.form_type = self.result["form_type"]
        self.form_options = self.result["form_options"]
        self.tax_form = self.result["tax_form"]
        self.tax_options = self.result["tax_options"]
        self.inn = self.result["inn"]
        self.non_res_fields = self.result["non_res_fields"]
        self.document_scan = self.result["document_scan"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]
        self.check_company_title = self.result["check_company_title"]
        self.check_company_subtitle = self.result["check_company_subtitle"]
        self.check_company_buttons = self.result["check_company_buttons"]
        self.wrong_inn = self.result["wrong_inn"]


class SubmitStepData(Enum):
    RU = dict(
        title_one_service="Ваша заявка на договор",
        subtitle_one_service="Мы сформировали оферту на заключение договора с сервисом. "
        "Вы можете скачать её перед завершением заполнения анкеты.",
        description_one_service="Нажимая на кнопку «Отправить заявку», вы направляете оферту на заключение договора "
        "в отношении Пакета Дистрибуции «{program}»",
        send_one_service="Отправить заявку",
        title="Ваши заявки на договор",
        subtitle="Для каждого сервиса мы сформировали оферту на заключение договора. Вы можете скачать или посмотреть "
        "каждую из них перед завершением заполнения анкеты. Если оферта для любого из сервисов вас не "
        "устраивает, вы можете просто не отправлять по нему заявку.",
        description="Нажимая на кнопку «Отправить заявки», вы направляете оферты на заключение договоров в отношении "
        "Пакетов Дистрибуции {programs}",
        send="Отправить заявки",
        download="Скачать",
        back="Назад",
        error="Выберите хотя бы один Пакет дистрибуции.",
    )
    EN = dict(
        title_one_service="Your application for the contract",
        subtitle_one_service="We have created an offer to conclude a contract. "
        "You can download or view it before completing the questionnaire.",
        description_one_service="By clicking on the «Submit request» button, you send offer to conclude contract for "
        "Yandex Distribution Package «{program}»",
        send_one_service="Submit request",
        title="Your applications for the contract",
        subtitle="For each service, we have created an offer to conclude a contract. You can download or view each of"
        " them before completing the questionnaire. If you are not satisfied with the offer for any of the "
        "services, you can simply not send a request for it.",
        description="By clicking on the «Submit requests» button, you send offers to conclude contracts for Yandex "
        "Distribution Packages {programs}",
        send="Submit requests",
        download="Download",
        back="Back",
        error="Select at least one Distribution Pack.",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title_one_service = self.result["title_one_service"]
        self.subtitle_one_service = self.result["subtitle_one_service"]
        self.description_one_service = self.result["description_one_service"]
        self.send_one_service = self.result["send_one_service"]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.description = self.result["description"]
        self.send = self.result["send"]
        self.download = self.result["download"]
        self.back = self.result["back"]
        self.error = self.result["error"]


class SignerStepData(Enum):
    RU = dict(
        title="Подписант",
        subtitle="Для составления договора нам нужны данные подписанта — представителя организации, "
        "с которым мы будем его заключать.",
        fio="Фамилия, имя, отчество",
        position="Должность",
        role="Подписант действует на основании",
        position_roles=["Устава", "Доверенности"],
        roles=["Свидетельства о регистрации", "Доверенности"],
        continue_="Продолжить",
        back="Назад",
        required_field="Обязательное поле.",
    )
    EN = dict(
        title="Signatory",
        subtitle="To draw up a contract, we need the data of the signatory-the representative "
        "of the organization with whom we will conclude it.",
        fio="Last name, first name, patronymic",
        position="Position",
        role="The signatory acts on the basis of",
        position_roles=["Charter", "Power of attorney"],
        roles=["Certificate of registration", "Power of attorney"],
        continue_="Continue",
        back="Back",
        required_field="The field is required.",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.subtitle = self.result["subtitle"]
        self.fio = self.result["fio"]
        self.position = self.result["position"]
        self.role = self.result["role"]
        self.position_roles = self.result["position_roles"]
        self.roles = self.result["roles"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]
        self.required_field = self.result["required_field"]


class SelfEmployedStepData(Enum):
    RU = dict(
        title="Стать самозанятым",
        description="Теперь из вашего дохода не будет удерживаться НДФЛ по ставке 13%, вы будете получать"
        " полную сумму дохода и самостоятельно сможете платить налог по специальной ставке 6%. "
        "Изменения вступят в силу уже с 1 числа этого месяца.",
        continue_="Продолжить",
        back="Назад",
    )
    EN = dict(
        title="Become self-employed",
        description="Now your income will not be deducted from personal income tax at the rate of 13%, you "
        "will receive the full amount of income and you will be able to pay tax at a "
        "special rate of 6%. The changes will take effect from the 1st of this month.",
        continue_="Continue",
        back="Back",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.description = self.result["description"]
        self.continue_ = self.result["continue_"]
        self.back = self.result["back"]


class AppformTestData:
    def __init__(self, lang: str) -> None:
        self.first_step_data = FirstStepData[lang.upper()]
        self.personal_step_data = PersonalStepData[lang.upper()]
        self.snils_step_data = SnilsStepData[lang.upper()]
        self.payment_details = PaymentDetailsStepData[lang.upper()]
        self.legal_entity = LegalEntityStepData[lang.upper()]
        self.signer = SignerStepData[lang.upper()]
        self.self_employed = SelfEmployedStepData[lang.upper()]
        self.submit = SubmitStepData[lang.upper()]
