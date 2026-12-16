# Sources: lexicography, style guides and evidence for plain Russian

Theme `ru--style`. Each heading below is a source key that `ru-style-candidates.json` cites. "Read" says whether the text itself was read (`first-hand`) or only a description of it (`second-hand`). Quotations stay within one sentence; the rest is paraphrase.

## Measured readers

### hse-laws-2020

- **Citation**: Григорьева Н. Л., Кнутов А. В., Плаксин С. М., Синятуллин Р. Х., Успенская А. М., Чаплинский А. В. Сложность российских законов. Опыт синтаксического анализа. М.: Изд. дом Высшей школы экономики, 2020. 311 с. ISBN 978-5-7598-2174-8. doi:10.17323/978-5-7598-2174-8.
- **URL**: https://id.hse.ru/data/2020/06/02/1603992329/Сложность_российских_законов_сайт.pdf
- **Read**: first-hand (PDF, chapters 1–2: the metric table, the experiment design and its results, tables 2.7 and 2.8).
- **What it measures**: 41 readers with legal education (20 law master's students and graduates of МГУ and ВШЭ, 21 practicing lawyers and legal scholars) read 10 fragments of federal laws in August 2019. Each fragment was chosen to be extreme on one syntactic parameter. The study measured reading time per 100 words, answers to comprehension questions with and without a time limit, and subjective difficulty ratings, and combined them into an integral difficulty score. A low share of verbs among all words was the largest single contributor to difficulty (complexity coefficient 26.7, an 18% share); long substantive noun phrases came second (23.0, 15%). The share of passive verbs gave a coefficient of 7 and was left out of the final list. The hypothesis that gerund phrases (деепричастные обороты) make a text harder was refuted (coefficient −25.4). The authors conclude that law texts should use many verbs and avoid long noun phrases.
- **Written for**: legislators and legal drafters; readers tested were legal professionals reading statutes.
- **Bounds**: one fragment per parameter, 41 readers, legal texts only; the parameters are syntactic counts, so the study supports constructions (verbs against verbal nouns, short noun phrases), not single words.

## Reference data

### freq-2009

- **Citation**: Ляшевская О. Н., Шаров С. А. Частотный словарь современного русского языка (на материалах Национального корпуса русского языка). М.: Азбуковник, 2009.
- **URL**: http://dict.ruslang.ru/freq.php; data file http://dict.ruslang.ru/Freq2011.zip (`freqrnc2011.csv`).
- **Read**: first-hand (the data file; frequencies below are looked up in it). The readme gives the base as the Russian National Corpus for 1950–2007, about 92 million tokens.
- **What it measures**: lemma frequency in instances per million (ipm), range and dispersion. It prescribes nothing; the entries use it to show which of two synonyms a reader meets more often.
- **Written for**: lexicographers, teachers of Russian, compilers of learner minimums, NLP.
- **Bounds**: the corpus ends in 2007 and is general, so IT slang (`баг`, `коммит`, `деплой`) is absent or rare in it even where engineers use it daily.

Frequencies of pairs the candidates use (ipm, rank in parentheses):

| Approved | ipm | Barred | ipm |
|--|--|--|--|
| этот | 5414 (14) | данный | 241 (441) |
| проверить | 66.1 | верифицировать | 0.5 |
| из-за | 289.6 | ввиду / вследствие | 15.2 / 24.0 |
| примерно | 107.8 | приблизительно | 17.6 |
| сразу | 486.0 | незамедлительно | 7.3 |
| заранее | 63.0 | заблаговременно | 3.7 |
| потом / затем | 1006 / 241 | впоследствии | 47.7 |
| сначала | 184.6 | предварительно | 18.9 |
| о | 3407 | касательно / относительно (prep.) | 1.7 / 48.6 |
| найти / определить | 424 / 121 | идентифицировать | 5.8 |
| показать | 277.7 | продемонстрировать | 25.1 |
| работать | 611.2 | функционировать | 14.0 |
| начать | 473.3 | инициировать | 8.1 |
| правильный / верный | 92.4 / 89.8 | корректный | 5.8 |
| случай | 709.7 | кейс | 4.1 |
| использовать | 249.6 | задействовать | 10.6 |
| функция / возможность | 119.6 / 407.5 | функциональность / функционал | 2.1 / 0.5 |
| следить | 75.8 | мониторить | absent |
| ограничить | 26.9 | лимитировать | 1.4 |
| являться | 522.9 (179) | — | — |

`являться` is frequent (rank 179), so frequency alone does not argue against it.

### trki-b1-2015

- **Citation**: Андрюшина Н. П. (отв. ред.), Битехтина Г. А., Клобукова Л. П., Норейко Л. Н., Одинцова И. В. Лексический минимум по русскому языку как иностранному. Первый сертификационный уровень. Общее владение. 7-е изд. (электронное). СПб.: Златоуст, 2015. 200 с. Part of the official materials of the Российская государственная система тестирования граждан зарубежных стран по русскому языку (ТРКИ-1, CEFR B1).
- **URL**: https://portal.tpu.ru/SHARED/k/KLN/Studywork/studywork/Лексический минимум В1.pdf
- **Read**: first-hand (preface and alphabetical list; headwords were checked by script against the extracted text).
- **What it prescribes**: the 2300 lexical units a B1 learner must know. The preface names frequency in frequency dictionaries, use in textbooks of Russian as a foreign language and thematic frequency among its selection criteria. Its synonym appendix pairs `необходимо — надо, нужно`, `сейчас — теперь, в настоящее время` and `немедленно — сразу`.
- **Written for**: foreign learners and the examiners who test them.
- **Checked membership**: in the list — `этот`, `являться`, `проверять/проверить`, `помогать`, `участвовать`, `решать`, `использовать`, `из-за`, `так как`, `чтобы`, `если`, `нужно`, `необходимо`, `около`, `сейчас`, `сразу`, `немедленно`, `затем`, `потом`, `сначала`, `однако`, `показывать`, `начинать`, `работать`, `случай`, `верный`. Not in the list — `данный`, `осуществлять`, `обеспечивать`, `примерно`, `приблизительно`, `ввиду`, `вследствие`, `наличие`, `отсутствие`, `касаться`, `относительно`, `согласно`, `предварительно`, `впоследствии`, `указанный`, `идентифицировать`, `функция`, `реализовать`, `корректный`, `правильный`.

## Editors and style guides

### gal-1972

- **Citation**: Галь Н. Слово живое и мёртвое: Из опыта переводчика и редактора. М.: Книга, 1972 (first edition; many later editions). Chapter «Берегись канцелярита!».
- **URL**: https://soulibre.ru/Слово_живое_и_мёртвое._1._Берегись_канцелярита!_(Нора_Галь)
- **Read**: first-hand (the whole chapter in an online copy; the edition of that copy is not stated on the page).
- **What it prescribes**: replace a verbal noun, above all one with a light verb, by a verb; prefer the short, native, everyday word to a long, bookish or borrowed one; drop needless `является` and `будучи`; replace a passive with an active verb and a named actor. Its central sentence: «В огромном, подавляющем большинстве случаев лучше заменить существительное (особенно отглагольное!) глаголом.» On borrowed words she holds that each word is good in its place, and she objects to a borrowing that displaces a plain Russian word (`трансформировалось` → `изменилось`, `экстрагируется` → `извлекается`).
- **Written for**: literary translators and editors; the examples come mostly from translated fiction and journalism.

### chukovsky-1962

- **Citation**: Чуковский К. И. Живой как жизнь: Разговор о русском языке. М.: Молодая гвардия, 1962 (first edition). Глава шестая «Канцелярит».
- **URL**: https://document.wikireading.ru/9552
- **Read**: first-hand (chapter 6 in an online copy).
- **What it prescribes**: names the disease «канцелярит»; official formulas belong to official papers and become harmful in speech, fiction, science and journalism. Examples relevant here: `ввиду отсутствия` against `за неимением`, `вышеизложенное`, `нижеследующее`, `что касается`, `лимитирует`, `заострим вопрос`, `по какому вопросу`, `мероприятия … для активизации`, and «Пора начать борьбу за подметание улиц» against «Подметайте улицы».
- **Written for**: the general reader; journalists, editors, teachers.

### rozental-1997

- **Citation**: Розенталь Д. Э. Справочник по правописанию и стилистике. 1997 edition as labeled by the online copy (publisher not checked). Sections used: § 140 «Устранение канцеляризмов и штампов», § 177 «Формы сказуемого» (п. «Расщепление» сказуемого), § 213 «Конструкции с отглагольными существительными».
- **URL**: https://pravopisanie_i_stilistika.academic.ru/141/ (§ 140), https://pravopisanie_i_stilistika.academic.ru/178/ (§ 177), https://pravopisanie_i_stilistika.academic.ru/214/ (§ 213)
- **Read**: first-hand (the three sections).
- **What it prescribes**: § 177 pairs a split predicate with its plain verb (`оказывать помощь` → `помогать`, `принимать участие` → `участвовать`, `производить осмотр` → `осматривать`, `производить проверку` → `проверить`, `происходит рост` → `растёт`, `идёт снижение` → `снижается`) and keeps the split form where it is a term (`произвести посадку самолёта`). § 213 lists the faults of verbal nouns — no tense, aspect or voice, hence ambiguity; artificial words; strings of genitives; split predicates; official tone — and three repairs: a subordinate clause (`вследствие неполучения` → `так как не получили`), a `чтобы` clause (`для устранения` → `чтобы устранить`) and a gerund phrase (`за счёт привлечения` → `привлекая`). It accepts verbal nouns in terms, official documents, headlines and for brevity. § 140 lists stock phrases (`имеет место отставание`, `в ходе решения задач`, `поставить/увязать/утрясти/заострить вопрос`), the new prepositions (`в деле`, `в части`, `за счёт`, `по линии`, `в силу`, `при наличии`, `в лице`), stock adjective–noun pairs (`широкий размах`, `активная поддержка`, `конкретные задачи`) and the empty `дело`, `факт`; official words are in place in business papers, not in the press.
- **Written for**: editors, proofreaders and journalists.

### andreeva-2023

- **Citation**: Андреева Ю. Министерство доверия. Как государству общаться с гражданами. М.: Фонтеграфика, 2023. 240 с. ISBN 978-5-6048900-1-1. The PDF is hosted on the РАНХиГС site.
- **URL**: https://www.ranepa.ru/upload/doc/1/ministerstvo_doveriya.pdf
- **Read**: first-hand (method section of chapter 3 and chapter 5 «Стилистика текста», pp. 34–77).
- **What it prescribes**: «понятный язык» for government replies to citizens. Канцеляризмы such as `данный`, `вышеуказанный`, `в настоящий момент`, `по причине` are tolerable in official replies; their excess is канцелярит. Five signs of канцелярит with repairs: verbal nouns (`При выявлении Вами несоблюдения` → `Если Вы выявите несоблюдение`), the passive (`Вами было отвечено` → `Вы ответили`), split predicates (`принять решение` → `решить`, `достигнуть договорённости` → `договориться`, `осуществить переход` → `перейти`, `оказывать поддержку` → `поддерживать`, `принимать участие` → `участвовать`), compound prepositions (`в целях недопущения / во избежание` → `чтобы не допустить`; `по причине / ввиду / в силу / в связи` → `из-за`) and strings of cases. It warns that `проводим обучение` and `обучаем`, `провести встречу` and `встретиться` differ in meaning.
- **Method**: a corpus of government replies to citizens, official websites and a survey of civil servants; it measured no reader's comprehension, so its entries are `advice`.
- **Written for**: civil servants who answer citizens.

### ms-ru-2024

- **Citation**: Microsoft. Russian Localization Style Guide. PDF, 57 pp.; file created April 2024, modified September 2024.
- **URL**: https://download.microsoft.com/download/c/8/a/c8ab1532-a15d-4f94-96c2-9740bc230757/rus-rus-StyleGuide.pdf (from https://aka.ms/russian-styleguide)
- **Read**: first-hand (sections 2.1.2–2.1.5 and 4.1.4–4.1.8).
- **What it prescribes**: everyday words over bookish ones, verbs over verbal nouns, no "generic verb + verbal noun". A table of words to avoid: `в данный момент, в текущий момент` → `сейчас`; `впоследствии` → `затем, потом, далее, позднее`; `вывести на печать` → `распечатать`; `вывести на экран` → `показать`; `выполнить действия` → `сделать`; `вышеуказанный` → `указанный, этот`; `задать конфигурацию` → `настроить`; `идентифицировать` → `определить, обнаружить, найти`; `иметь место` → `быть, возникать`; `иметься` → `быть` or no verb; `нижеперечисленные` → `указанные ниже, следующие`; `обеспечивает/предоставляет возможность` → `позволяет, помогает`; `обратитесь к` (a document) → `см.`; `предварительно` → `сначала`; `присутствовать`, `существовать` → `быть` or no verb. Conjunctions and prepositions: `вследствие того, что`, `поскольку` → `так как, потому что`; `в целях, с целью` → `чтобы, для`; `однако` → `но`; `вследствие` → `из-за, так как, потому что, в связи с`; `посредством` → `с помощью`; `касательно, относительно` → `о`. Do not translate "this" as `данный`, which a reader can confuse with `данные` 'data'. Drop `операция`, `процедура`, `действие` before a verbal noun; translate "make sure + verb" as the action verb. Modern loanwords that have entered dictionaries (`спам`, `хакер`) are acceptable.
- **Written for**: translators localizing Microsoft software, documentation and marketing into Russian; readers are product users.

### gramota-spravka

- **Citation**: Справочное бюро портала «Грамота.ру». Answers № 331321 (31 March 2026), № 278379, № 301581.
- **URL**: https://gramota.ru/poisk?query=канцеляризм&mode=spravka
- **Read**: first-hand (the answer list on the search page).
- **What it prescribes**: № 331321 holds that `является` and `данный` are канцеляризмы only outside the business sphere, mainly in speech: «считать, будто бы слова является и данный в любых случаях являются канцеляризмами, — глубокое заблуждение.» № 278379 calls `ключевая функциональность` a канцеляризм, though grammatical. № 301581: `этот год` may replace `текущий год`, which is not an error.
- **Written for**: the general public asking about the norm.
- **Use here**: a counterweight; it bounds the entries for `является`, `данный` and `функциональность`.

### lyashevskaya-2016

- **Citation**: Ляшевская О. Н. Индексы удобочитаемости как мера оценки сложности текста. Тезисы доклада на семинаре НУГ, НИУ ВШЭ, 2016.
- **URL**: https://ling.hse.ru/data/2016/12/15/1111563794/Readability%20talk.pdf
- **Read**: first-hand.
- **What it says**: readability indices rest on presumptions that short sentences are easier, long words hinder reading, and a reader slows down on low-frequency or unfamiliar words; lexical measures include the share of words outside learner minimums (A1, A2) and mean lemma frequency. The coefficients of such formulas are fitted to experts' grades of texts, and word length may matter little for adult educated readers.
- **Written for**: linguists and developers of readability tools.
- **Use here**: names the principle behind the `proposal` entries that rest on frequency and the learner minimum; it reports no reader test of its own.

### ilyakhov-2016

- **Citation**: Ильяхов М., Сарычева Л. Пиши, сокращай: Как создавать сильный текст. М.: Альпина Паблишер, 2016.
- **URL**: https://infogra.ru/books/maksim-ilyahov-pishi-sokrashhaj-kak-sozdavat-silnyj-tekst (summary read)
- **Read**: second-hand (a published summary of the book, not the book).
- **What it prescribes**: delete stop words — introductory filler (`итак`, `допустим`, `как известно`), evaluations (`уникальный`, `современный`), intensifiers (`максимально`), stock phrases, канцеляризмы (`с целью недопущения`, `сохраняется вероятность`, `было принято решение`); use verbs and the active voice in place of verbal nouns and the passive (`было оказано воздействие на рычаг` → `повернул рычаг`).
- **Written for**: authors of commercial, media and corporate texts.

## Not opened

These sources carry no entry.

- **Главред (glvrd.ru), М. Ильяхов, А. Буров, 2014–** — the service's own rule pages were not found; only search-result summaries of third-party reviews were seen, which name classes such as канцеляризм, слабый глагол, неопределённость, оценка.
- **Розенталь Д. Э. Справочник по правописанию, произношению, литературному редактированию, § 142 «Употребление заимствованных слов»** — the copies tried (rozental.gramatik.ru, evartist.narod.ru, e-reading.club) failed on TLS or returned garbled Cyrillic; only a search summary was seen.
- **Голуб И. Б., Розенталь Д. Э. Книга о хорошей речи. 1997** — seen only as a search snippet listing отыменные предлоги.
- **Мильчин А. Э. Справочная книга редактора и корректора; Методика и техника редактирования текста** — no full text located within this run.
- **Оборнева И. В. Автоматизированная оценка сложности учебных текстов на основе статистических параметров. Дис. … канд. пед. наук. М., 2006** — seen only through search summaries, which disagree on its coefficients and corpus; the formula measures syllables and sentence length, not word choice.
- **Лаборатория юридического дизайна НИУ ВШЭ, survey of 938 citizens and 148 business representatives on a consumer-law fragment (reported 2025)** — seen only as a search summary of news reports (vestnikip.ru/news/9478); it measures overall comprehension of one fragment, not word choice.
- **Солнышкина М. И. и др., работы о лингвистическом профилировании и сложности русских текстов (журнал «Русистика», РУДН)** — not opened within the run's budget.
