"""Localised transformer services and quotation options. Illustrations are fictitious."""

SERVICE = {
    "de": {
        'title': 'Transformatorenwartung in Hürth und Köln',
        'description': ('Wartung für Öl- und Trockentransformatoren in Hürth, Köln und im Rhein-Erft-Kreis. Inspektion, '
         'Reinigung, elektrische Messungen, Ölanalyse im Labor und Wartungsbericht.'),
        'topic': 'Transformatorenwartung',
        'teaser': ('Inspektion, Reinigung, Messungen und Ölanalyse mit Laborbericht. Ein Ansprechpartner für alle '
         'Arbeiten.'),
        'more': 'Zum Service',
        'menu_name': 'Transformatoren',
        'back': 'Photovoltaik und alle Leistungen',
        'heading': ('Trafowartung', 'aus einer Hand'),
        'lead': ('Wir warten Ihre Leistungs- und Verteiltransformatoren gemeinsam mit unseren Fachpartnern. Sie '
         'stimmen mit uns einen Termin ab und erhalten einen Bericht, der zeigt, was erledigt ist und was '
         'als Nächstes ansteht.'),
        'cta': 'Angebot anfragen',
        'explore': 'Leistungen ansehen',
        'scope': 'Welchen Trafo betreiben Sie?',
        'types': ('Öltransformator', 'Trockentransformator'),
        'checks': [('Inspektion und Reinigung',
          'Wir kontrollieren Kessel, Dichtungen, Durchführungen und Kühlflächen auf sichtbare Schäden und '
          'Leckagen. Die vereinbarte Reinigung richtet sich nach Bauart und Herstellerangaben.'),
         ('Ölprobe und Laborbefund',
          'Wir organisieren die fachgerechte Probenahme. Das Partnerlabor bestimmt z. B. Wassergehalt und '
          'Durchschlagspannung. Eine Analyse der gelösten Gase (DGA) kann separat beauftragt werden.'),
         ('Wicklungen und Kühlung',
          'Wir prüfen Wicklungen und Stützer auf sichtbare Schäden, erfassen Ablagerungen und reinigen die '
          'vereinbarten Flächen und Luftkanäle nach Herstellervorgabe.'),
         ('Temperatur und Lüfter',
          'Je nach Ausstattung prüfen wir die Funktion von Temperaturfühlern, Überwachungsgerät und Lüftern. '
          'Abweichungen halten wir im Bericht fest.')],
        'scope_note': ('Auch Reparaturen, etwa an Dichtungen oder Lüftern, können Sie bei uns anfragen. Wir weisen '
         'Ersatzteile, Fremdleistungen und erforderliche Abschaltzeiten im Angebot gesondert aus.'),
        'result': 'Was im Wartungsbericht steht',
        'example': 'Muster · fiktive Werte',
        'unit': 'Öltransformator',
        'sample': ('Befund',
         'Der Wassergehalt ist gegenüber der letzten Probe gestiegen. Allein daraus lässt sich die Ursache '
         'nicht bestimmen.',
         'Nächster Schritt',
         'Das Labor prüft die Vergleichbarkeit der Proben. Der Betreiber vereinbart mit uns, ob und wann '
         'eine Kontrollprobe sinnvoll ist.'),
        'plan': [('Vor dem Einsatz',
          'Wir sichten die letzten Berichte und klären mit Ihnen, welche Verbraucher versorgt bleiben '
          'müssen. Im Angebot stehen Leistungen, Zuständigkeiten und das geplante Abschaltfenster.'),
         ('Am Einsatztag',
          'Nach den erforderlichen Freigaben führen wir und unsere Fachpartner die vereinbarten Arbeiten '
          'aus. Wir dokumentieren den Zustand vor und nach der Wartung sowie die Messwerte je Trafo.'),
         ('Nach der Wartung',
          'Sie erhalten den Wartungsbericht mit Fotos, soweit vor Ort erlaubt, und den beauftragten Mess- '
          'und Laborberichten. Wir ordnen offene Punkte nach Dringlichkeit und vereinbaren Verantwortliche '
          'und Termine.')],
        'faq': 'Häufige Fragen',
        'questions': [('Wie oft muss mein Trafo gewartet werden?',
          'Es gibt keinen pauschalen Jahresrhythmus. Herstellerangaben, Belastung, Umgebung und bisherige '
          'Befunde bestimmen den Wartungsbedarf. Erforderliche Prüffristen werden getrennt anhand der '
          'Gefährdungsbeurteilung festgelegt.'),
         ('Sind Messungen im Preis enthalten?',
          'Sie entscheiden, welche Messungen Sie anfragen. Wir prüfen, was für die Anlage sinnvoll ist, und '
          'weisen Messungen und Laborleistungen im Angebot einzeln aus. Wiederkehrende Prüfungen vereinbaren '
          'wir separat.'),
         ('Wer arbeitet an der Anlage?',
          'Progress-Elektro ist Ihr Ansprechpartner für den gesamten Auftrag. Facharbeiten übernehmen dafür '
          'qualifizierte und beauftragte Personen aus unserem Team oder geeignete Partnerbetriebe. '
          'Schalthandlungen erfolgen nur mit Berechtigung und Auftrag für die jeweilige Anlage. Ölproben '
          'untersucht ein externes Labor. Wo die AwSV einen Fachbetrieb verlangt, setzen wir einen '
          'entsprechend zertifizierten Betrieb ein.'),
         ('Ersetzt die Wartung eine wiederkehrende Prüfung?',
          'Nein. Wir berücksichtigen je nach Anlage die BetrSichV, die einschlägige DGUV Vorschrift 3 bzw. 4 '
          'und DIN VDE 0105-100. Eine erforderliche Prüfung nach § 14 BetrSichV wird separat durch eine zur '
          'Prüfung befähigte Person durchgeführt und dokumentiert.'),
         ('Wie lange steht die Anlage still?',
          'Das hängt vom Arbeitsumfang, der Schaltplanung und einer möglichen Ersatzversorgung ab. Wir '
          'stimmen das Zeitfenster vor der Beauftragung mit Ihnen ab.')],
        'contact': 'Angebot anfragen',
        'invite': ('Wählen Sie die gewünschten Arbeiten. Wenn die Bauart noch unklar ist, reichen Ort und Anliegen. '
         'Verwenden Sie vorhandene Unterlagen. Betreten Sie für die Anfrage keine Trafostation.'),
        'kind': 'Bauart',
        'unknown': 'Andere / noch nicht bekannt',
        'fields': [('Ort oder PLZ', '50354 Hürth'),
         ('Leistung und Spannung', '1.000 kVA · 10/0,4 kV'),
         ('Mögliches Abschaltfenster', 'z. B. samstags, 8–12 Uhr')],
        'hint': 'z. B. zwei Trafos, letzte Wartung im Juni 2025',
        'metric': 'Wassergehalt im Öl',
        'prior': 'Vorprobe',
        'current': 'Neue Probe',
        'choose': 'Gewünschte Leistungen',
        'optional': 'Mehrfachauswahl möglich',
        'tip': 'Anzahl, letzte Wartung oder Rückfrage',
        'options': [('service', 'Wartung und Reinigung', 'Inspektion, Reinigung und Funktionskontrolle'),
         ('measure',
          'Elektrische Messungen',
          'z. B. Isolations- und Wicklungswiderstand, Übersetzungsverhältnis'),
         ('oil', 'Ölprobe und Laboranalyse', 'Wassergehalt, Durchschlagspannung oder Gasanalyse (DGA)'),
         ('thermal', 'Thermografie', 'Wärmebilder unter geeigneten Betriebsbedingungen'),
         ('repair', 'Instandsetzung', 'Befund klären, Ersatzteile und Reparatur anbieten'),
         ('regular', 'Regelmäßige Wartung', 'Wartungsplan für einen oder mehrere Standorte')],
        'note': ('Sie wählen, was wir anbieten sollen. Die Ausführung richtet sich nach Zustand, Herstellerangaben '
         'und Gefährdungsbeurteilung.'),
        'dry_note': 'Ölanalysen sind für Trockentransformatoren nicht vorgesehen.',
        'picker': 'Leistungen auswählen',
        'to_form': 'Weiter zur Anfrage',
        'summary': 'Ihre Auswahl',
        'add': 'Auswahl ändern',
        'unset': 'Umfang gemeinsam klären',
        'figure': '1.000 kVA · 10/0,4 kV',
        'ppm': 'mg/kg',
    },
    "ru": {
        'title': 'Обслуживание силовых трансформаторов в Хюрте и Кёльне',
        'description': ('Комплексное обслуживание масляных и сухих трансформаторов в Хюрте, Кёльне и районе Рейн-Эрфт. '
         'Осмотр, очистка, измерения, анализ масла и отчёт.'),
        'topic': 'Обслуживание силовых трансформаторов',
        'teaser': 'Осмотр, очистка, измерения и лабораторный анализ масла. Один контакт по всем работам.',
        'more': 'Об услуге',
        'menu_name': 'Трансформаторы',
        'back': 'Солнечные станции и все услуги',
        'heading': ('Обслуживание', 'трансформаторов'),
        'lead': ('Мы вместе с профильными партнёрами обслуживаем силовые и распределительные трансформаторы. Вы '
         'согласуете с нами время отключения и получаете общий отчёт: что сделано, какие замечания остались '
         'и что делать в первую очередь.'),
        'cta': 'Запросить предложение',
        'explore': 'Состав работ',
        'scope': 'Какой у вас трансформатор?',
        'types': ('Масляный трансформатор', 'Сухой трансформатор'),
        'checks': [('Осмотр и очистка',
          'Проверяем состояние бака, уплотнений, вводов и радиаторов. Отмечаем видимые повреждения и следы '
          'утечки масла. Очищаем согласованные поверхности с учётом требований производителя.'),
         ('Отбор проб и анализ масла',
          'Организуем отбор проб. Партнёрская лаборатория определяет, например, влагосодержание и пробивное '
          'напряжение. Отдельно можно заказать хроматографический анализ растворённых газов (DGA).'),
         ('Обмотки и охлаждение',
          'Осматриваем обмотки и опорные изоляторы, отмечаем загрязнения и видимые повреждения. Очищаем '
          'согласованные поверхности и воздушные каналы по инструкции производителя.'),
         ('Контроль температуры',
          'В зависимости от комплектации проверяем работу термодатчиков, блока контроля температуры и '
          'вентиляторов. Отклонения фиксируем в отчёте.')],
        'scope_note': ('Если нужен ремонт, например замена уплотнений или вентиляторов, его тоже можно заказать у нас. В '
         'предложении отдельно укажем запчасти, работы партнёров и необходимое время отключения.'),
        'result': 'Что будет в отчёте',
        'example': 'Пример · условные данные',
        'unit': 'Масляный трансформатор',
        'sample': ('Наблюдение',
         'По сравнению с прошлой пробой содержание воды в масле выросло. По двум значениям нельзя установить '
         'причину.',
         'Следующий шаг',
         'Лаборатория проверит, сопоставимы ли пробы. Вместе с заказчиком решим, нужен ли повторный анализ и '
         'когда его провести.'),
        'plan': [('До выезда',
          'Изучаем прошлые отчёты и уточняем, какие потребители должны остаться под напряжением. В '
          'предложении указываем объём работ, исполнителей и время отключения.'),
         ('В день обслуживания',
          'После получения необходимых разрешений наши специалисты и партнёры выполняют согласованные '
          'работы. Для каждого трансформатора фиксируем состояние до и после обслуживания и результаты '
          'измерений.'),
         ('После обслуживания',
          'Передаём отчёт с фотографиями, если съёмка разрешена, а также протоколы заказанных измерений и '
          'анализов. Расставляем замечания по срочности и согласуем ответственных и сроки.')],
        'faq': 'Частые вопросы',
        'questions': [('Как часто нужно проводить обслуживание?',
          'Единого годового интервала нет. Учитываются указания производителя, нагрузка, условия '
          'эксплуатации и результаты осмотров. Сроки обязательных проверок определяются отдельно на '
          'основании оценки рисков.'),
         ('Входят ли измерения в стоимость?',
          'Вы отмечаете желаемые измерения. Мы уточняем, какие из них нужны для вашего оборудования, и '
          'отдельно указываем их стоимость и цену лабораторных работ. Периодические проверки согласуем '
          'отдельно.'),
         ('Кто работает на оборудовании?',
          'Progress-Elektro ведёт заказ от заявки до отчёта. Работы выполняют специалисты нашей команды и '
          'профильных партнёров с необходимой квалификацией и поручением. Переключения выполняет только '
          'персонал, уполномоченный на это на конкретном объекте. Пробы масла исследует внешняя лаборатория. '
          'Если по AwSV требуется сертифицированный подрядчик, привлекаем его.'),
         ('Заменяет ли обслуживание периодическую проверку?',
          'Нет. В зависимости от объекта учитываем BetrSichV, применимое предписание DGUV Vorschrift 3 или 4 '
          'и DIN VDE 0105-100. Если необходима проверка по § 14 BetrSichV, её отдельно проводит и '
          'документирует специалист с соответствующей квалификацией (zur Prüfung befähigte Person).'),
         ('Сколько продлится отключение?',
          'Это зависит от состава работ, плана переключений и наличия резервного питания. Возможное время '
          'отключения согласуем с вами до оформления заказа.')],
        'contact': 'Запросить предложение',
        'invite': ('Выберите работы. Если тип трансформатора неизвестен, достаточно указать место и задачу. '
         'Используйте имеющиеся документы. Для заявки не заходите в подстанцию.'),
        'kind': 'Тип трансформатора',
        'unknown': 'Другой / пока неизвестно',
        'fields': [('Город или индекс', '50354 Hürth'),
         ('Мощность и напряжение', '1 000 кВА · 10/0,4 кВ'),
         ('Когда возможно отключение', 'Например, в субботу с 8 до 12')],
        'hint': 'Например: два трансформатора, последнее ТО в июне 2025 года',
        'metric': 'Содержание воды в масле',
        'prior': 'Прошлая проба',
        'current': 'Новая проба',
        'choose': 'Какие работы нужны?',
        'optional': 'Можно выбрать несколько',
        'tip': 'Количество, дата последнего ТО или вопрос',
        'options': [('service', 'Обслуживание и очистка', 'Осмотр, очистка и проверка работы оборудования'),
         ('measure',
          'Электрические измерения',
          'Например, сопротивление изоляции и обмоток, коэффициент трансформации'),
         ('oil',
          'Отбор проб и анализ масла',
          'Влагосодержание, пробивное напряжение или анализ растворённых газов (DGA)'),
         ('thermal', 'Тепловизионное обследование', 'Термограммы при подходящем режиме нагрузки'),
         ('repair', 'Ремонт', 'Уточнить дефект и предложить запчасти и работы'),
         ('regular', 'Регулярное обслуживание', 'План обслуживания одного или нескольких объектов')],
        'note': ('Вы выбираете, что включить в предложение. Окончательный объём зависит от состояния оборудования, '
         'требований производителя и оценки рисков.'),
        'dry_note': 'Для сухих трансформаторов анализ масла не предусмотрен.',
        'picker': 'Выбрать работы',
        'to_form': 'Перейти к заявке',
        'summary': 'Вы выбрали',
        'add': 'Изменить выбор',
        'unset': 'Обсудить объём работ',
        'figure': '1 000 кВА · 10/0,4 кВ',
        'ppm': 'мг/кг',
    },
    "en": {
        'title': 'Transformer maintenance in Hürth and Cologne',
        'description': ('Maintenance of oil-filled and dry-type transformers in Hürth, Cologne and Rhein-Erft. Inspection, '
         'cleaning, electrical measurements, oil analysis and reporting.'),
        'topic': 'Power transformer maintenance',
        'teaser': 'Inspection, cleaning, measurements and laboratory oil analysis. One contact for the entire job.',
        'more': 'Explore service',
        'menu_name': 'Transformers',
        'back': 'Solar and all services',
        'heading': ('Transformer', 'maintenance'),
        'lead': ('We service power and distribution transformers together with specialist partners. You agree the '
         'shutdown window with us and receive one report showing what was done and what to address next.'),
        'cta': 'Request a quote',
        'explore': 'View services',
        'scope': 'Which type of transformer do you operate?',
        'types': ('Oil-filled transformer', 'Dry-type transformer'),
        'checks': [('Inspection and cleaning',
          'We check the tank, seals, bushings and cooling surfaces for leaks and visible damage. Cleaning '
          "follows the manufacturer's guidance for the design."),
         ('Oil sampling and analysis',
          'We arrange sampling by a qualified specialist. Our partner laboratory can test moisture content '
          'and breakdown voltage. Dissolved gas analysis (DGA) is available separately.'),
         ('Windings and cooling',
          'We inspect windings and supports for visible damage, record deposits and clean the agreed '
          "surfaces and air passages in line with the manufacturer's instructions."),
         ('Temperature and fans',
          'Depending on the equipment installed, we test temperature sensors, monitoring relays and fans. We '
          'record any deviations in the report.')],
        'scope_note': ('You can also request repairs, such as seal or fan replacement. We itemise spare parts, '
         'subcontracted work and required downtime in the quotation.'),
        'result': 'Inside your service report',
        'example': 'Example · illustrative figures',
        'unit': 'Oil-filled transformer',
        'sample': ('Finding',
         'The water content is higher than in the previous sample. These two readings alone do not establish '
         'the cause.',
         'Next step',
         'The laboratory reviews whether the samples are comparable. We agree with the operator whether and '
         'when to take a follow-up sample.'),
        'plan': [('Before the visit',
          'We review earlier reports and identify loads that must stay online. Our quotation lists the work, '
          'who will carry it out and the proposed shutdown window.'),
         ('On site',
          'Once the required authorisations are in place, our team and specialist partners carry out the '
          'agreed work. We document measurements and the condition of each transformer before and after '
          'maintenance.'),
         ('After maintenance',
          'You receive the service report with photos where permitted and the commissioned test and '
          'laboratory reports. We prioritise outstanding actions and agree who will take them on and by '
          'when.')],
        'faq': 'Common questions',
        'questions': [('How often is maintenance needed?',
          "There is no universal annual interval. The manufacturer's instructions, loading, environment and "
          'previous findings guide maintenance planning. Mandatory inspection intervals are determined '
          'separately based on the risk assessment.'),
         ('Does the price include electrical tests?',
          'Choose the measurements you would like to request. We review what is suitable for the equipment '
          'and quote measurements and laboratory services individually. Periodic inspections are agreed '
          'separately.'),
         ('Who works on the equipment?',
          'Progress-Elektro is your point of contact for the entire job. Qualified, assigned personnel from '
          'our team or specialist contractors perform the work. Switching requires authority and an '
          'assignment for the installation concerned. An external laboratory analyses the oil. Where the '
          'AwSV requires a certified specialist contractor, we engage one.'),
         ('Does maintenance replace a periodic inspection?',
          'No. Depending on the site, we take account of BetrSichV, the applicable DGUV Vorschrift 3 or 4 '
          'and DIN VDE 0105-100. Where § 14 BetrSichV requires an inspection, a person qualified for that '
          'inspection (zur Prüfung befähigte Person) carries it out and records it separately.'),
         ('How long will the shutdown last?',
          'It depends on the work, the switching plan and the availability of backup power. We agree the '
          'window with you before you place an order.')],
        'contact': 'Request a quote',
        'invite': ('Choose the work you need. If the type is unknown, the site location and your request are enough. '
         'Use existing records. Do not enter a substation to prepare your enquiry.'),
        'kind': 'Transformer type',
        'unknown': 'Other / not yet known',
        'fields': [('Town or postcode', '50354 Hürth'),
         ('Power and voltage', '1,000 kVA · 10/0.4 kV'),
         ('Possible shutdown window', 'e.g. Saturdays, 8 am to noon')],
        'hint': 'For example: two units, last serviced in June 2025',
        'metric': 'Water content in oil',
        'prior': 'Previous sample',
        'current': 'Latest sample',
        'choose': 'Select services',
        'optional': 'Choose any that apply',
        'tip': 'Number of units, last service or question',
        'options': [('service', 'Maintenance and cleaning', 'Inspection, cleaning and functional checks'),
         ('measure',
          'Electrical measurements',
          'For example, insulation resistance, winding resistance and turns ratio'),
         ('oil',
          'Oil sampling and lab analysis',
          'Moisture content, breakdown voltage or dissolved gas analysis (DGA)'),
         ('thermal', 'Thermal imaging', 'Thermal images under suitable operating conditions'),
         ('repair', 'Repairs', 'Review the fault and quote parts and labour'),
         ('regular', 'Scheduled maintenance', 'Service plan for one or more sites')],
        'note': ('Select the work you would like us to quote. The final scope depends on equipment condition, '
         'manufacturer instructions and the risk assessment.'),
        'dry_note': 'Oil analysis does not apply to dry-type transformers.',
        'picker': 'Select services',
        'to_form': 'Continue to enquiry',
        'summary': 'Your selection',
        'add': 'Edit selection',
        'unset': 'Discuss scope with us',
        'figure': '1,000 kVA · 10/0.4 kV',
        'ppm': 'mg/kg',
    },
}
