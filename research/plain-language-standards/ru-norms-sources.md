# Russian norms and official guidance on word choice: sources

These sources feed `ru-norms-candidates.json`. The Russian standards and federal guidance fix categories, such as one term per concept, no foreign words that have an equal Russian word, no colloquial words and no signs in place of words. They also name a closed set of modal words and signs. Their word-for-word replacement pairs come almost only from the Accounts Chamber guide and the easy-to-read documents. Entries with standing `proposal` apply a source's category to frequent words in engineering writing, and each one names that category in its `why`.

Each key below is used in the `source` field of the candidates.

## Sources used

### `gost-r-2.105`

- **Citation:** ГОСТ Р 2.105-2019. Единая система конструкторской документации. Общие требования к текстовым документам (с Изменениями № 1, 2). Москва: Российский институт стандартизации, 2025 (official edition). Approved by Rosstandart order of 29.04.2019 No. 175-ст; date of introduction 2020-02-01. The brief calls it "ГОСТ 2.105-2019". The document in force is the national standard ГОСТ Р 2.105-2019.
- **URL:** https://files.stroyinf.ru/Data/708/70827.pdf (also https://docs.cntd.ru/document/1200164120)
- **Read:** first-hand (full text, clauses 5.2.1–5.2.5 and section 6).
- **Word choice:**
  - 5.2.1: the product name must be full and identical at first mention, and one short name may replace it afterwards.
  - 5.2.2: lists the words for mandatory requirements («должен», «следует», «необходимо», «требуется», «разрешается только», «не допускается», «запрещается», «не должен», «не следует», «не подлежит», «не могут быть») and for other provisions («могут быть», «как правило», «при необходимости», «допускается», «разрешается»). It allows the narrative form («применяют», «указывают») and requires terms established by standards, otherwise those common in the literature.
  - 5.2.3: bars colloquial phrases, technicisms and professionalisms; different near-synonymous terms for one concept; foreign words and terms when equal Russian ones exist; arbitrary word formation; word abbreviations other than those set by spelling rules, standards or the document itself; and shortened unit designations without numbers.
  - 5.2.4: in running text, bars the signs «−», «+» and «⌀» before values (the words «минус», «плюс» and «диаметр» are required). It also bars mathematical signs (>, <, =, ≥, ≤, ≠) and «№», «%» without numerical values.
- **Texts and readers:** design and other text documents for engineering products of all industries and for construction; the readers are engineers, manufacturers and maintenance staff.

### `gost-1.5-2001`

- **Citation:** ГОСТ 1.5-2001. Межгосударственная система стандартизации. Стандарты межгосударственные, правила и рекомендации по межгосударственной стандартизации. Общие требования к построению, изложению, оформлению, содержанию и обозначению (с Изменениями № 1, 2). Put into effect in Russia by Gosstandart resolution of 10.04.2002 No. 145-ст.
- **URL:** https://meganorm.ru/Data2/1/4294846/4294846580.htm
- **Read:** first-hand (clauses 3.9 and 4.1).
- **Word choice:**
  - 4.1.3: use terms defined in the standard or standardized terms.
  - 4.1.4: gives the words for requirements (the 5.2.2 set of `gost-r-2.105`, plus «подлежит»). For limits it gives «должно быть не более (не менее)» and «не должно превышать». For deviations it gives «могут быть», «как правило», «при необходимости», «допускается», «разрешается», and for recommendations «рекомендуется», «не рекомендуется», «целесообразно», «нецелесообразно».
  - 4.1.5: bars colloquial phrases, technicisms and professionalisms; synonymous terms for one concept; foreign words when equal Russian words exist; and arbitrary word formation.
  - 4.1.6: bars «−» and «⌀» and the signs without numbers, as `gost-r-2.105` does.
- **Texts and readers:** interstate standards and rules of the CIS standardization system; the readers are the users of a standard (industry, test laboratories, regulators).

### `gost-r-1.5-2012`

- **Citation:** ГОСТ Р 1.5-2012. Стандартизация в Российской Федерации. Стандарты национальные. Правила построения, изложения, оформления и обозначения.
- **URL:** https://files.stroyinf.ru/Data2/1/4293782/4293782248.pdf
- **Read:** first-hand (section 4).
- **Word choice:** 4.1 applies the wording rules of ГОСТ 1.5-2001, section 4, to national standards, and 4.2 admits terms standardized at the national level. Its own text adds no rule on words, so it backs only the entry on standardized terms.
- **Texts and readers:** Russian national standards, for the same readers as `gost-1.5-2001`.

### `gost-19.106`

- **Citation:** ГОСТ 19.106-78. Единая система программной документации. Требования к программным документам, выполненным печатным способом (с Изменением № 1). Approved by USSR State Committee for Standards resolution of 18.12.1978 No. 3350.
- **URL:** https://meganorm.ru/Data2/1/4294850/4294850038.htm
- **Read:** first-hand (clauses 2.2.1–2.2.2).
- **Word choice:** 2.2.1 requires that terms and definitions be uniform and follow the standards, otherwise the common technical literature, and that they be listed in a list of terms. 2.2.2 admits abbreviations per ГОСТ 2.316 and requires any further abbreviations to be listed.
- **Texts and readers:** printed program documents (specifications, descriptions, manuals); the readers are developers, operators and users of software.

### `r-50.1.075`

- **Citation:** Р 50.1.075-2011. Рекомендации по стандартизации. Разработка стандартов на термины и определения. Approved by Rosstandart order of 28.03.2011 No. 35-ст.
- **URL:** https://files.stroyinf.ru/Data2/1/4293799/4293799694.htm
- **Read:** first-hand (section 5).
- **Word choice:**
  - 5.4: a term expresses one concept, and one concept is expressed by one term. Polysemy and synonymy break this. One synonym is standardized and the others are listed as not recommended (mark «Нрк»). Where two concepts share one word form, each gets its own term («классификация» for the object, «классифицирование» for the process).
  - 5.7: bars a description standardized in place of a term and recommends dropping low-information elements. It keeps «запись» for the result of «процесс записи».
  - 5.9: terminology should rest on Russian words, avoiding needless borrowings («вертолет, а не геликоптер»). It admits international terms that are established in Russian.
- **Texts and readers:** terminology standards; the readers are terminologists and the authors of standards. I treat its prescriptions as `advice` because the document is a recommendation, except where a GOST prescribes the same rule.

### `minjust-mu-2023`

- **Citation:** Методические указания по юридико-техническому оформлению нормативных правовых актов федеральных органов исполнительной власти. Approved by order of the Ministry of Justice of Russia of 31.08.2023 No. 222 (registered 01.09.2023 No. 75075; in force from 02.10.2023).
- **URL:** https://legalacts.ru/doc/prikaz-miniusta-rossii-ot-31082023-n-222-ob-utverzhdenii/ (official publication: http://publication.pravo.gov.ru, document 605900933)
- **Read:** first-hand (section IX, pp. 78–90, and p. 51).
- **Word choice:**
  - p. 79: norms must be clearly worded and must not allow ambiguous reading.
  - p. 82: requires the official style with imperative formulations, and bars figurative comparisons, jargon and vernacular notions.
  - p. 84: requires precise and concise wording and bars synonyms for the same concepts.
  - p. 85: requires affirmative and narrative forms and bars double negation («не должен не содержать»).
  - p. 86: abbreviations must reproduce the initial letters, exclude ambiguity and be expanded in the text. «Фамилия, имя, отчество (при наличии)» replaces «ФИО», and the words «глава», «статья», «пункт», «подпункт», «абзац» are not abbreviated.
  - p. 51: in amending acts, «цифры», not «числа».
- **Texts and readers:** regulatory acts of federal executive bodies submitted for state registration; the readers are drafters, Minjust reviewers, courts and citizens.

### `fz-53`

- **Citation:** Федеральный закон от 01.06.2005 № 53-ФЗ «О государственном языке Российской Федерации», article 1, part 6 (as amended).
- **URL:** https://legalacts.ru/doc/federalnyi-zakon-ot-01062005-n-53-fz-o/
- **Read:** first-hand (article 1).
- **Word choice:** in the state uses of Russian, words and expressions that do not match the norms of the modern literary language are barred. The exception is foreign words that have no commonly used Russian analogues and appear in the normative dictionaries.
- **Texts and readers:** the spheres where Russian is used as the state language, such as official bodies, official documents, advertising and the media. The law does not govern private technical writing, so it only backs the foreign-word category.

### `ach-2022`

- **Citation:** Счетная палата Российской Федерации. Как написать отчет простым и доступным языком: методические рекомендации. Approved by the Board of the Accounts Chamber on 05.04.2022. Prepared by the department of external communications. ISBN 978-5-6044979-8-2.
- **URL:** https://ach.gov.ru/upload/iblock/3d7/jl4hhnknk5znve8f228zkw93yxzjftmu.pdf. The host refused connections from this network, so I read the Web Archive copy: https://web.archive.org/web/2024id_/https://ach.gov.ru/upload/iblock/3d7/jl4hhnknk5znve8f228zkw93yxzjftmu.pdf
- **Read:** first-hand (sections 3–5).
- **Word choice:** this source gives most of the barred→recommended pairs, each in a "не рекомендуется / рекомендуется" table.
  - Verbs over noun phrases: «Произвести проверку» → «Проверить»; «Происходит рост производительности труда» → «Растет производительность труда»; «…с использованием … системы» → «…использовать … систему».
  - Active over passive constructions: «приводит к невозможности осуществления реального мониторинга» → «мы не можем отслеживать».
  - Goals stated as verbs: «Анализ мер» → «Проанализировать меры».
  - Empty introductory phrases dropped. The guide lists «кроме того», «вместе с тем», «таким образом», «необходимо отметить», «с учетом изложенного», «как представляется», «необходимо подчеркнуть».
  - Lists replace «во-первых, во-вторых».
  - Chains of genitives are broken: «В целях лучшей постановки дела повышения уровня жизни» → «Чтобы повысить уровень жизни».
  - «согласно» takes the dative.
  - Adverbial participles need the same subject: «Проведя анализ данных, было принято решение» → «мы приняли решение».
  - Abbreviations and terms are expanded at first mention, and only the short form given after «далее» is used.
- **Texts and readers:** audit reports of the Accounts Chamber; the readers are parliament, government, the press and the public.

### `ksp-sev-2022`

- **Citation:** Контрольно-счетная палата города Севастополя. Методические рекомендации по составлению отчетов и заключений по результатам контрольных и экспертно-аналитических мероприятий. Approved by Board resolution of 08.07.2022 No. 52.
- **URL:** http://ksp-sev.ru/wp-content/uploads/2023/02/МР-по-составлению-отчетов-и-заключений-по-результатам-КМ-и-ЭАМ.pdf
- **Read:** first-hand.
- **Word choice:** the document says it is based on `ach-2022` and repeats its rules on verbs, verbal nouns, the active voice, introductory phrases, repeats, participles and abbreviations, mostly without the example tables. I cite it only beside `ach-2022`, as evidence that a second public body adopted those rules.
- **Texts and readers:** audit reports of a regional audit chamber; the readers are the city legislature, executive bodies and the public.

### `stb-2595`

- **Citation:** СТБ 2595-2021. Ясный язык. Основные положения. Государственный стандарт Республики Беларусь. Минск: Госстандарт, 2021 (in force from 01.10.2021). The text is in Russian, with a Belarusian title.
- **URL:** https://tcson-logoisk.by/wp-content/uploads/2026/05/СТБ-Ясный-язык.pdf (an unofficial copy published by a social-service center)
- **Read:** first-hand (sections 3–5 and annex A).
- **Word choice:**
  - 4.2 sets a frequency principle: of «лошадь», «кобыла», «мерин», «жеребенок», use the most frequent, «конь».
  - 5.5.1 requires frequent words, the same words for the same phenomena, objects and actions, and the direct form of address.
  - 5.5.2 says to avoid:
    - long and hard words, abbreviations and acronyms;
    - the particle «не» and the letter «ё»;
    - hard terms, foreign words and polysemous words;
    - figurative words, idioms, metaphors and jargon;
    - participial and adverbial-participle phrases;
    - pronouns («я», «его», «это») used instead of naming the person or object.
  - 5.5.3: a term that cannot be replaced is explained in the text or in an end glossary, never in a footnote.
  - 5.6 covers numbers: avoid percentages in favor of «половина» or «большая часть», and write units in full.
- **Texts and readers:** easy-to-read information, at levels A1–B1, for people with intellectual disabilities, speech-development disorders, weak reading skills, memory or hearing impairments, dementia, brain injury or stroke, low education, or a weak command of the country's language (section 1). This is a Belarusian national standard for Russian-language texts, so I take from it only the rules that also hold for an engineer reader. I left out the bans on «не», «ё», percentages and exact dates.

### `mintrud-frc-2024`

- **Citation:** Министерство труда и социальной защиты РФ; ФГБУ ФНОЦ МСЭ и Р им. Г. А. Альбрехта; Федеральный ресурсный центр по формированию доступной среды. Технологии доступной коммуникации: методические рекомендации. Санкт-Петербург, 2024.
- **URL:** https://www.frcds.ru/wp-content/uploads/2025/03/MR-tekhnologii-komunikatsii-2024.pdf
- **Read:** first-hand (table 3 and the example tables).
- **Word choice:** table 3 repeats the word list of `stb-2595` and adds a preference for the active voice. Its examples include «Ремонтировать машину» → «Ремонтировать автомобиль» for polysemy, and replacing pronouns by the name of the object.
- **Texts and readers:** texts for disabled people with intellectual impairments; the readers are social-service and rehabilitation specialists who write these texts.

### `mintrud-frc-2025`

- **Citation:** Министерство труда и социальной защиты РФ; ФГБУ ФНОЦ МСЭ и Р им. Г. А. Альбрехта. Доступно — понятно в коммуникации: от теории к действиям. Учебно-методическое пособие. Санкт-Петербург, 2025.
- **URL:** https://www.frcds.ru/wp-content/uploads/2025/12/UMP-kom-dost-pon.pdf
- **Read:** first-hand (pp. 48–54).
- **Word choice:**
  - It defines «ясный язык» (easy-to-read, for people with special needs) and «простой язык» (plain language, for the mass audience).
  - It summarizes the Belarusian requirements on vocabulary: exclude polysyllabic, low-frequency, terminological, borrowed and polysemous words, abbreviations and numerals.
  - It recommends replacing professional terms with understandable words and keeping direct word order.
  - It names readability formulas adapted for Russian (Flesch–Kincaid, Coleman–Liau, ARI, SMOG, Dale–Chall) and the tool plainrussian.ru.
- **Texts and readers:** accessible communication with disabled people; the readers are specialists who prepare such texts.

### `cbr-kid-2020`

- **Citation:** Банк России. Банк России предлагает единый формат информирования потребителей о финансовых продуктах. Press release of 29.05.2020 on a consultation paper about key information documents (КИД).
- **URL:** https://www.cbr.ru/press/event/?id=6787
- **Read:** first-hand for the press release; I did not open the consultation paper itself.
- **Word choice:** a КИД should be 2–3 pages, written in simple language, without an abundance of financial and legal terms, and not in small print. It names no words.
- **Texts and readers:** pre-contract information on financial products; the readers are retail consumers.

### `promt-cl`

- **Citation:** Малышева И. (head of the translation department, PROMT). Выбирайте выражения, или Контролируемый язык. PROMT news page, undated.
- **URL:** https://www.promt.ru/press/news/Vybirayte_vyrazheniya_ili_Kontroliruemyy_yazyk_/
- **Read:** first-hand.
- **Word choice:** the article names the principle "one word, one meaning" as the basis of technical documentation and gives Russian examples tested on machine translation:
  - colloquial «Я щас форвардну его мыло» → «Я сейчас перешлю его письмо»;
  - an ambiguous «карт» → «географических карт»;
  - a pronoun «Она» → the noun «Запись»;
  - the rare derivative «переклассифицируемый» → «повторно классифицируемый».

  The examples are demonstrations, not measurements.
- **Texts and readers:** Russian source texts meant for machine translation and technical documentation; the readers are translators and technical writers.

### `duma-mr-2021`

- **Citation:** Методические рекомендации по юридико-техническому оформлению законопроектов (редакция 2021 года). Prepared by the State-Legal Directorate of the President, the legal directorates of the State Duma, the Government and the Federation Council, and the Ministry of Justice.
- **URL:** https://rulaws.ru/acts/Metodicheskie-rekomendatsii-po-yuridiko-tehnicheskomu-oformleniyu-zakonoproektov-(redaktsiya-2021-goda)/ (an earlier edition: https://fadn.gov.ru/assets/files/95/kFbl7soybE2lb2R2G48fe67i3ypmhNJi.pdf)
- **Read:** second-hand for the 2021 edition, read through a page-summarizing fetch tool that quoted the clauses. I read the earlier edition PDF first-hand, and it has no section on language.
- **Word choice:** fixed terms of amendment technique: «вступление в силу» for laws and «введение в действие» only for codes; «изменение» in titles; «цифры», not «числа»; «отменить» for a law not yet in force. It bars clarifying phrases such as «в части…» and «в связи…» in titles of amending bills. It backs one entry, «в части».
- **Texts and readers:** federal bills; the readers are the bodies with the right of legislative initiative.

## Rules beyond words

### `gost-r-2.105`

- Text is brief and clear and admits only one reading (5.2.2).
- Names of commands, modes and signals are put in quotation marks (5.2.5).
- Each numbered point holds one provision (6.5.1).
- A heading states the content of its section briefly (6.6.1).
- A list has at least two items, and one document keeps one list style (6.7).

### `gost-1.5-2001`

- Text is brief, precise, unambiguous, logically ordered, and necessary and sufficient for its scope (4.1.2).
- Requirements are verifiable by objective methods (4.1.2).
- Messages and annexes are written in narrative form (4.1.4).
- A definition is one sentence; further explanation goes into notes (3.9.4).

### `gost-19.106`

- Text is brief and clear and admits only one reading (2.2.1).
- Terms are collected in a list of terms, and extra abbreviations in a list of abbreviations (2.2.1–2.2.2).

### `r-50.1.075`

- A definition names the nearest genus and the distinguishing features (6.2).
- A term has the length its system of terms needs and no more (5.7).

### `minjust-mu-2023`

- Avoid complex constructions, namely multi-part compound and complex sentences and sentences with detached phrases (p. 84).
- Use affirmative and narrative sentences, and avoid conditional and interrogative ones (p. 85).
- Order provisions from general to particular, without internal contradictions or duplication (pp. 80–81).
- Write dates and numbers the same way throughout the act (p. 88).

### `ach-2022`

- One sentence carries one thought, and an example goes into its own sentence (5.1).
- A paragraph has three to four sentences and one main thought (5.1).
- The meaning comes at the start of a sentence, and explanations and document references come at the end (5.3).
- Subject first, predicate second; a modifier before its noun; an object after its governing word (5.1).
- Long sentences are split, and «который» is not repeated in one sentence (5.6).
- Do not repeat a word or its cognates within a sentence, and do not start neighboring sentences with the same introductory phrase (5.6).
- Avoid brackets for essential information (section 4).
- Numerical data go to tables and charts, and references to regulations go to footnotes (section 4).
- A report opens with key results: goals as verbs, results, conclusions and recommendations (3.3).

### `stb-2595`

- The text has an introduction, a main part and a conclusion, in chronological order (5.1).
- A sentence has at most 20 words (A2: at most 18) and starts on a new line (5.1, annex A).
- A sentence carries one thought; no semicolons; avoid the question form (5.1).
- Paragraphs are divided by meaning (5.2).
- Levels A1, A2 and B1 match readers who know about 500, 1,000 and 1,800 words (annex A).
- A draft is checked in sessions with three or four expert readers from the target group. The last session uses a reader who took no part in making the text (4.9).

### `mintrud-frc-2024`

- Short sentences, one thought per sentence and one subject per sentence where possible.
- A long sentence is split where a reader aloud would pause.

### `mintrud-frc-2025`

- Do not put two thoughts in one sentence, and keep direct word order.
- Check readability with formulas adapted for Russian.

### `cbr-kid-2020`

- A key information document is 2–3 pages long and uses no small print.

### `promt-cl`

- Limit subordinate clauses, introductory phrases and pronouns, and watch sentence length.

### `fz-53`

- The norms of the literary language are those fixed in the normative dictionaries, reference books and grammars that the Government approves (article 1, part 3).

## Where sources disagree

- **Synonyms for repeated words.** `ach-2022` 5.6 suggests replacing a repeated word with a synonym, or introducing variants such as «нацпроект» and «НП», to avoid tautology. `gost-r-2.105`, `gost-1.5-2001`, `minjust-mu-2023` and `r-50.1.075` bar synonyms for one concept, and the same guide's 5.10 asks for one short form. The candidates follow the one-term rule.
- **Participial phrases.** `ach-2022` 5.6 also suggests varying syntax with participial phrases, while its 5.3 and `minjust-mu-2023` p. 84 ask to limit them. The candidates follow the limit.
- **Modal words.** GOST lists several equal words for one modality. The modal entries choose one word each, which is why their standing is `proposal`.

## Opened, no entries

- **Приказ Минюста России от 04.05.2007 № 88** (explanations on preparing acts of federal executive bodies; no longer in force). URL: https://files.stroyinf.ru/Data2/1/4293767/4293767265.htm. Read first-hand. On language it only requires compliance with the rules of Russian.
- **Комментарии к Методическим рекомендациям по юридико-техническому оформлению законопроектов** (Apparatus of the State Duma, 2013). URL: http://duma.gov.ru/media/files/7zv1xvbop45SoeEVDqAYUKYsA3m3Wi6c.pdf. Read first-hand in part. Its rules are structural: it asks for titles that cannot be read ambiguously and gives no word list.

## Not opened

- **ГОСТ Р 58049-2017** (operational documentation for aviation equipment). A public project describes its section 8.2 as the rules of «Упрощенный технический русский», the Russian counterpart of ASD-STE100. The owner barred any list derived from ASD-STE100, so I did not open it.
- **«Упрощенный технический русский» specification (АВИАОК Интернешнл) and the ТехноRUS checker** (http://www.technorus.ru/). The same reason applies: the search results describe them as a Russian analogue of Simplified English.
- **GitHub projects erwinete/asd-ste100-ru and loadkpi/simplified-technical-russian-skill.** Both describe themselves as adaptations of ASD-STE100 or of ГОСТ Р 58049-2017, so they are barred.
- **Dissertation «Разработка и исследование методов и моделей автоматической проверки текстов на соответствие требованиям технической документации»** (tekhnosfera.com). It checks texts against the УТР specification, so the same reason applies.
- **Проект приказа Минтруда России «Об утверждении рекомендаций по подготовке и применению текстов, отвечающих потребностям инвалидов с интеллектуальными нарушениями»** (prepared 17.10.2025; https://www.garant.ru/products/ipo/prime/doc/56935157/). Not opened within the budget. A search summary shows only its definition of «ясный язык».
- **Проект Методических указаний Минюста (28.04.2023)** (https://www.garant.ru/products/ipo/prime/doc/56856794/). Not opened. A search summary says the draft advised avoiding the conjunctions «но», «а» and «хотя» where possible, and the approved text of `minjust-mu-2023` does not contain that advice.
- **Консультативный доклад Банка России о ключевых информационных документах (2020).** Only its press release (`cbr-kid-2020`) was read.
- **СТБ 2631-2023 «Ясный язык. Требования к процессу подготовки информации на ясном языке»** (Belarus). Not opened within the budget. It is a process standard.
- **Методические рекомендации Минюста ПМР по юридико-техническому оформлению проектов законов** (http://justice.idknet.com/). Not opened, because they are not Russian guidance. A search summary says they bar «обычно», «нередко» and «по возможности» in bills.
