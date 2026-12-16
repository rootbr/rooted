# Review of the merged Russian vocabulary

Input: `.state/ru-merged.json`, 165 entries, and the 20 conflicts of `.state/ru-conflicts.md`. Output: `ru-vocabulary.json`, 128 entries (norm 18, evidence 2, advice 66, proposal 42). The brief's check prints 0 conflicts and no bad entry.

The section «The comparison with STE and УТР» records the second pass, which took the draft to 212 entries; the counts above are those of the first review. «For the owner» at the end covers both passes, and the owner question numbers in the first review's record follow that list.

The `not` field is read as the page builder of `handing-over-to-readers` reads it: each item is a word or phrase searched for literally, as a whole word and in any case, and `*` at the end extends it to every word that starts with the text before it. So a `not` item must be a Russian word or phrase that only ever means what the approved term means. It cannot be a description, a category name or a word with a note in brackets. Many changes below follow from that reading.

## Dropped

- «фамилия, имя, отчество»: a norm for normative legal acts. In our texts «ФИО» names a data field, so barring it would rename a thing in the system.
- «по»: a preposition with many meanings cannot be held to one. Its sense "according to" goes to «согласно», and «предусматривающ*» also means "which stipulates". Its bar on «согласно» is the conflict resolved below.
- «распечатать»: user-interface copy from the Microsoft localization guide. Printing does not come up in our texts.
- «сначала»: its only barred word, «предварительно», also means "tentatively" in reports («предварительно причина — …»). Without it the entry bars nothing.
- «назвать предмет вместо слова «вопрос»»: «поставить вопрос» also means "raise a question", which our texts do. «увязать вопрос», «утрясти вопрос» and «заострить вопрос» are office clichés our texts never meet.
- «без слов-спутников»: journalistic clichés («широкий размах», «горячий отклик», «живейший интерес»). «конкретные задачи» carries meaning in our texts.
- «см.»: its only barred phrase, «обратитесь к», also means "contact a person" in instructions («обратитесь к администратору»).
- «идентификатор»: user-interface copy. The Microsoft guide keeps «ИД» as its own interface term, and our texts write ID.
- «извлечь»: «экстрагир*» belongs to chemistry and never comes up in our texts.
- «оставлять за собой»: the legal formula «резервирует за собой право» never comes up in our texts.
- «обходиться дорого»: «сопряжён*» also names conjugate and mating parts in engineering, and «сопряжено с расходами» never comes up in our texts.
- «внедрить»: its only barred form, «имплементир*», means "implement code" in our texts. That form now lives in «реализовать» as «имплемент*».

## Merged

- «утвердительная форма вместо двойного отрицания» now holds «прямое утверждение вместо двойного отрицания»: it is the same pattern, and both entries barred «не может не».
- «слово вместо знака в тексте» now holds «минус», «плюс», «диаметр», «больше», «меньше», «равно», «больше или равно», «меньше или равно», «не равно», «номер» and «процент»: these are one GOST R 2.105 5.2.4 rule. As word entries, each gave the word one meaning it does not have in our texts: «больше» also means "no longer" («больше не работает»).
- «глагол вместо отглагольного существительного с пустым глаголом» now holds «…со служебным глаголом»: it is the same pattern. Its concrete pairs moved to the word entries, and it keeps the general pattern with two examples.
- «отследить» now holds «отслеживать» and «следить»: they have the same meaning, and both barred «мониторить».
- «нужно» now holds «необходимо»: «необходимо» was approved for the same meaning, an action is required. «необходимо» is now barred, and owner question 3 asks about this.
- «но» now holds «однако»: «но» barred «однако» while «однако» was approved for the same contrast.
- «прямое утверждение без пустого вводного оборота» now holds «без вводного слова-пустышки»: it is the same pattern of empty introductory words.
- «действительный залог с названным деятелем» now holds «…с названным исполнителем»: it is the same pattern, and both barred «было принято решение».
- «короткое именное словосочетание без цепочки родительных падежей» now holds «без цепочки родительных падежей»: it is the same pattern.
- «простой предлог вместо отыменного» now holds «прямое дополнение вместо «в части»»: «в части» is one of the denominal prepositions, and both entries barred it.
- «если» now holds «если есть»: «при наличии» → «если есть» is a concrete pair, so it lives in the word entry.
- «этот» now holds «указанный»: both meant "the one already named", and «указанный» itself said «этот often suffices».
- «помочь» now holds «помогать»: they are an aspect pair. The term is the perfective form.
- «обновить» now holds «обновление»: «апдейт*» covers «апдейт», so there is one home for the barred form.
- «возможность» now holds «функции»: «функции» was approved for features, while «возможность» reserved «функция» for a function in code.
- «русское слово при наличии равнозначного» now holds «словарное заимствование вместо описательного оборота»: the second entry is the bound of the first, and R 50.1.075 5.9 itself admits established international terms.

## Split

- None. Where an entry carried two meanings, one meaning was kept (see "Meaning narrowed"), or the entry was merged or replaced.

## Approved word replaced

- «согласовать» → «одобрить»: «апрув*» names the reviewer's act («я апрувнул PR» = «я одобрил»). «согласовать» names the requester's act of obtaining agreement, so the barred word was no synonym of «согласовать».

## Barred word removed

- «проверить»: removed «провести проверку», which names a formal inspection, as the entry's own `why` said. Also removed «верифицир*» and «валидир*», the verbs of established quality-management terms (owner question 2).
- «не более»: removed «максимум», whose noun sense is "peak" («максимум нагрузки»). Removed «до» as an upper limit, a note the builder cannot match, and moved it to `is`.
- «не менее»: removed «минимум» (also a noun) and «как минимум» (also the hedge "at the very least"). Removed «от» as a lower limit, a note, and moved it to `is`.
- «допускается»: removed «дозволяется», which is archaic and never comes up in our texts. Removed «позволяется», a form of the approved verb «позволить».
- «слово вместо знака в тексте»: removed «-», «+», «>», «<», «=», «>=», «<=» and «!=». These are hyphens or code operators in our texts, and «+» also fires on «C++». Removed «%», «№», «≥», «≤» and «≠»: GOST allows them with a number, and a whole-word matcher cannot see whether a number is there. Kept «−*», «⌀*» and «Ø*», which GOST bars before any value.
- «полные слова «глава», «статья», «пункт», «подпункт», «абзац»»: removed «п.», because it also fires on «и т. п.».
- «для»: removed «направленный на», «направленные на» and «направленных на», which also mean "sent to" in networking («трафик, направленный на балансировщик»). Removed «в целях», whose home is «чтобы».
- «чтобы»: removed «для устранения», which holds the approved «для» and is one instance of a pattern. Removed «в целях недопущения», which «в целях» already covers.
- «согласно»: removed «согласно приказа», «согласно плана» and «согласно договора». They are errors of case, not synonyms, and the term itself masks them in the builder. The dative rule stays in `is`.
- «но»: removed «в то же время», which also means "at the same moment".
- «поэтому»: removed «таким образом», which also means "in this way".
- «прямое утверждение без пустого вводного оборота»: removed «соответственно» ("respectively") and «допустим» ("suppose", and the short adjective "permissible").
- «несколько»: removed «ряд», which also means "series" («временной ряд»).
- «из-за»: removed «в силу», because it fires on «вступить в силу». Removed «в связи с (of a cause)», a duplicate of «в связи с».
- «о»: removed «относительно» and «относительно (of a topic)», which also mean "relative to" («путь относительно корня»). Removed «по вопросу о», which «по вопросу» already covers.
- «этот»: removed «данные» and «данным», the noun "data" and its dative.
- «изучить»: removed «провести исследование», which names real research.
- «изменить»: removed «трансформир*». In our texts it means "transform data", which is «преобразовать», not «изменить».
- «ошибка»: removed «баг», «бага», «баги», «багов», «багу» and «багом», a loanword whose status is uncertain under rule 7 (owner question 1).
- «развернуть»: removed «задеплои*», «деплоить», «деплой» and «деплоя», a loanword whose status is uncertain under rule 7 (owner question 1).
- «журнал»: removed «лог», «логи», «логов», «логах» and «логе», a loanword whose status is uncertain under rule 7 (owner question 1).
- «выпуск»: removed «релиз*», a loanword whose status is uncertain under rule 7 (owner question 1).
- «найти»: removed «идентифицир*», the verb of the standardized term «идентификация» (owner question 2).
- «задача»: removed «проблема», which means a defect, not a task, as the brief's own example says.
- «совещание»: «митинг (in the sense «совещание»)» became «митинг». The note cannot be matched, and in our texts «митинг» means only a meeting.
- «тире или «это» вместо глагола-связки»: moved «существует» to «есть». It means "exists" and is no copula.
- «глагол в личной форме, который показывает, сделано ли действие»: removed «вопросы кадрового обеспечения обсудили», which holds a finite verb and never comes up in our texts. Moved «о выполнении плана» to `is`, because it holds the approved «о» and the builder would never match it.
- «сказать, что сделано»: removed «ваше обращение рассмотрено», a formula of replies to citizens that never comes up in our texts.
- «конкретный глагол вместо «мероприятия по»»: removed «развернуть мероприятия», which holds the approved «развернуть», and «практические мероприятия», a cliché.
- «когда»: removed «в ходе проведения», which «в ходе» already covers.
- «без пустого существительного перед отглагольным»: removed «операция удаления», whose home is «удалить», and «процесс развития движения», a journalistic example.
- «без пустых «факт» и «дело»»: removed «в деле», which is also literal ("in the file of a case"), and «дело повышения» and «факты безответственного отношения», Soviet clichés.
- «факт вместо оценки»: removed «уникальный», because «уникальный ключ» is a database term. Removed «необыкновенный», which never comes up in our texts.
- «без усилителя»: removed «максимально», because «максимально допустимое значение» is an engineering formula. Removed «ужасно», which never comes up in our texts.
- «действительный залог с названным деятелем»: moved «было принято решение» and «решение будет приниматься» to «решить». Removed «проведена проверка (when …)», a note, and «Вами было отвечено» and «жителям рекомендовалось», formulas of replies to citizens.
- «полное название единицы величины без числа»: replaced «несколько МБ» with «в МБ», because the old form holds the approved «несколько».

## Description moved out of `not`

Each of these entries held English descriptions or category names in `not`, which the builder would search for literally. They now hold `not: []` or concrete phrases, and the description is in `is`.

- «один термин для одного понятия»: the example «сервер / узел / машина» moved to `is`.
- «одно наименование изделия во всём тексте»: both descriptions dropped, and the rule is in `is`.
- «термин, установленный стандартом»: the description was dropped.
- «русское слово при наличии равнозначного»: the description was dropped.
- «литературное слово вместо разговорного или жаргонного»: the category names «техницизмы», «профессионализмы» and the others moved to `is`.
- «общепринятое слово вместо произвольного словообразования»: «переклассифицируемый» moved to `is` as the example.
- «аббревиатура, расшифрованная при первом упоминании»: the descriptions were dropped.
- «многозначное слово только с уточнением»: the descriptions moved to `is` as «машина» → «автомобиль».
- «назвать предмет вместо местоимения»: the pronoun list moved to `is`. Barring «он» or «это» would bar every pronoun.
- «прямое значение вместо образного»: the category names moved to `is`.
- «частотное слово вместо редкого синонима»: the description was dropped.
- «пояснение термина в тексте»: the descriptions moved to `is`.
- «прямое обращение к читателю»: «пользователю необходимо выполнить» moved to `is`. As a barred phrase it would also fire on a description of the product's flow.
- «краткий термин вместо описания понятия»: the rotor examples were dropped, because our texts never meet them.
- «разные слова для процесса и результата»: the description was dropped.
- «придаточное с «который» вместо цепочки причастных оборотов»: the description was dropped.
- «деепричастный оборот только при том же подлежащем»: the whole example sentences moved to `is`.
- «короткое именное словосочетание без цепочки родительных падежей»: the whole example phrases moved to `is`.

## Conflict resolved

- «согласно» was approved and also barred by «по»: «согласно» keeps the one meaning "according to a document", and «по» has many meanings. «по» is dropped, and «в соответствии с» moves to «согласно».
- «однако» was approved and also barred by «но»: «но» is kept. The Microsoft guide maps однако to но, «но» is used 11 times as often, and both are in B1, so the choice is register. The two entries are merged.
- «не может не» had two homes: they were merged into «утвердительная форма вместо двойного отрицания».
- «произвести проверку» had three homes: it is kept in «проверить» and removed from both constructions.
- «осуществить проверку» had two homes: it is kept in «проверить».
- «осуществить контроль» had two homes: it is kept in «проконтролировать».
- «провести анализ» had two homes: it is kept in «проанализировать».
- «происходит рост» had three homes: it is kept in «вырасти».
- «оказать содействие» had two homes: it is kept in «помочь».
- «оказать помощь» had two homes: it is kept in «помочь», which was merged with «помогать».
- «оказывать помощь» had two homes: it is kept in «помочь».
- «мониторить» had two homes: «отслеживать» and «следить» were merged into «отследить».
- «в целях» had two homes: it is kept in «чтобы». The Accounts Chamber guide rewrites it with «Чтобы», and «для» keeps only the plain noun.
- «было принято решение» had three homes: it is kept in «решить». The two passive-voice constructions were merged, and they keep other examples.
- «в части» had two homes: the two constructions were merged into «простой предлог вместо отыменного».
- «выполнить удаление» had two homes: it is kept in «удалить».
- «операция удаления» had two homes: it is kept in «удалить».
- «принимать участие» had two homes: it is kept in «участвовать».
- «установить подключение» had two homes: it is kept in «подключиться».
- «идёт снижение» had two homes: it is kept in «снизиться».
- «необходимо» was approved by its own entry and also named as a synonym in «нужно»: there is now one word, «нужно» (owner question 3).
- «функции» was approved for features while «возможность» reserved «функция» for code: the two entries were merged into «возможность».
- «этот» and «указанный» were both approved for "the one already named": they were merged into «этот».

## Aspect pairs

- «расти» → term «вырасти»; `is` names «вырасти / расти».
- «отслеживать» → term «отследить»; `is` names «отследить / отслеживать».
- «контролировать» → term «проконтролировать»; `is` names both forms.
- «поддерживать» → term «поддержать»; `is` names both forms.
- «снижаться» → term «снизиться»; `is` names both forms.
- «позволять» → term «позволить»; `is` names both forms.
- «ограничивать» → term «ограничить»; `is` names both forms.
- Every other verb entry now names both aspects in `is`. «использовать» and «реализовать» say that one form serves both aspects. «участвовать» and «работать» say that the verb has no perfective pair in this sense.

## Meaning narrowed

- «отправить»: the two meanings ("push commits" and "send a message") became one, "send something to a recipient or a remote repository".
- «поддержать»: "keep something working, or back someone" became "back a person, a decision or an effort", the sense of its barred «оказывать поддержку».
- «найти»: dropped «определить and обнаружить are its accepted near-synonyms», which approved three words for one meaning.
- «потом»: dropped «затем is its written synonym». «затем» is now neither approved nor barred.
- «так как»: dropped «потому что is its equal». «потому что» is now neither approved nor barred.
- «примерно»: dropped «около before a noun phrase», which approved a second word.
- «спасибо»: dropped «благодарю, благодарим in a letter», which approved more words.
- «правильный»: dropped «верный is its synonym».
- «можно»: "possible or allowed" became "possible". Permission in a requirement belongs to «допускается».
- «должен»: narrowed to a requirement on a named thing or person. An impersonal requirement takes «нужно».
- «установить»: narrowed to "install". To find out a cause, the text uses «найти», as `is` says.

## Sources, standing and facts corrected

- «из-за»: dropped minjust-mu-2023 and ach-2022, which support only general concision, and rozental-1997, whose § 140 backed the removed «в силу».
- «этот»: dropped gost-r-2.105, which names no rule on this word, and gramota-spravka, which bounds the entry and does not support it. Its bound stays in `why`.
- «задача»: dropped gal-1972, which backed only the removed «проблема». The standing advice became proposal.
- «изменить»: dropped gal-1972 and freq-2009, which backed only the removed «трансформир*». The standing advice became proposal, as for its sibling entries that rest on the Accounts Chamber guide's general rule.
- «проверить»: dropped freq-2009, which backed only the removed «верифицир*».
- «действительный залог с названным деятелем»: dropped hse-laws-2020. The test found the passive a weak factor and does not support the entry.
- «тире или «это» вместо глагола-связки»: dropped ms-ru-2024, which backed «существует», now moved to «есть». Dropped trki-b1-2015, freq-2009 and gramota-spravka, which are counterweights. The bound stays in `why`.
- «но»: dropped trki-b1-2015, a counterweight, since однако is in B1.
- «короткое именное словосочетание без цепочки родительных падежей»: the HSE share is 15%, as `ru-style-sources.md` gives it (coefficient 23.0, 15%), not 16%.

## Decisions taken by default

- **Overlapping barred forms.** Some barred phrases are kept in two entries, one phrase inside another: «в связи с» (from «из-за») sits inside «в связи с этим» (from «поэтому») and «в связи с тем, что» (from «так как»). There are 19 such pairs, all listed by the read-only check. Each specific phrase lives in its word entry, as rule 3 asks, and the general form lives in its own entry. The builder reports both on one occurrence.
- **«осуществл*».** The construction «конкретный глагол вместо «осуществлять»» keeps the general pattern. The concrete pairs («осуществить проверку» → «проверить» and the rest) stay in the word entries, as rule 3 describes.
- **Polysemous approved words.** Some approved words have a second sense common in our texts: «решить» also means "solve", «установить» also "establish", «отзыв» also "revocation", «срок» also "period", «развернуть» also "expand". Each entry states the one sense it covers. Only «отзыв» goes to the owner, because there the second sense is an established term.
- **Kept in scope.** «оплатить», «спасибо», «письмо» and «осмотреть» are kept as business and technical words. «полные слова «глава», «статья»…» is kept as a carried-over norm for citing clauses («пункт 5.2.3»).

## The comparison with STE and УТР

Input: the 128 entries above and 160 proposals: 40 from section 8.2 of ГОСТ Р 58049-2017 (`.state/gaps-utr.json`, lines U0–U39 below), 60 from the words ASD-STE100 approves (`.state/gaps-ste-approved.json`, A0–A59) and 60 from the words it does not approve (`.state/gaps-ste-not-approved.json`, N0–N59); each number is the proposal's place in its file, counted from 0. 26 terms came from two files and became one entry each. Proposals that asked for one entry under different names were merged as well: the three on «соответствующий», the two on ranges and the two on frequency, «возможно» with «возможный», «достаточно» with «достаточный», «сборка» with «собрать», «пройти» with «не пройти», the change to «сразу» with the new «быстро», the prohibition in a step with the imperative aspect, and the proposals on «упал», «сбой» and «успешно» in one construction.

Output: `ru-vocabulary.json`, 212 entries (norm 27, evidence 1, advice 65, proposal 119): 32 entries of the first review changed and 84 new. Of the 160 proposals, 92 were taken, 62 changed and 6 refused. The brief's two checks print no conflict and no bad entry.

### How the proposals were judged

- The tests of the first review, listed at the head of this file, and two more: a word that is also a common term of software engineering keeps that sense or stays unbarred; a rule of syntax stays a construction whose `not` holds two or three typical barred forms, or none where no form can be matched literally.
- **Standing and sources.** The gap files cite only a fragment of the standard, so I read section 8.2 itself to tell what it prescribes from what its examples only show. An entry whose rule 8.2 prescribes carries `gost-r-58049-8.2` and standing `norm`: direct word order (8.2.3.4), empty participles (8.2.3.11), the verb first and the plural imperative in a step (8.2.3.9), the active voice (8.2.3.3, 8.2.3.13), at most two nouns in a row (8.2.3.10), one command per sentence (8.2.5.2), concrete instructions (8.2.5.4), no «кнопка» or «ссылка» (8.2.3.18) and the order inside a warning (8.2.7). A word chosen under its rules on jargon, metaphors and foreign words (8.2.3.5, 8.2.3.6), or an entry one of its examples only showed, carries the same source with standing `proposal`, as the first review did for the jargon rule of GOST R 2.105 5.2.3. An entry an STE item showed carries `ste100-dictionary` and standing `proposal`. A changed entry keeps its sources and the strongest standing, in the order `merge_ru.py` uses (norm, evidence, advice, proposal), so «короткое именное словосочетание без цепочки родительных падежей» rose from evidence to norm and «действительный залог с названным деятелем» from advice to norm, while words added to an advice entry ride on its standing.

### Proposals from ГОСТ Р 58049-2017, section 8.2

- U0 «прямой порядок слов при совпадении падежей» (new): taken — construction, standing norm: 8.2.3.4 prescribes direct word order; `is` names the case where only the order shows the actor.
- U1 «предлог вместо пустого причастия» (new): changed — taken as a norm of 8.2.3.11, whose example drops a participle of place; «содержащ*» and «располагающ*» dropped, since «строки, содержащие…» names a real relation; «имеющ*» narrowed to «имеющий», «имеющие», so «имеющийся» stays.
- U2 «не допускается» (change): changed — «запрещается» taken; «запрещено» refused, the usual Russian rendering of HTTP 403 and of permission errors; «не следует» refused, it also means 'does not follow'; «нельзя» approved in its own entry, which took the aspect rule.
- U3 «должен» (change): changed — the bar of «следует» refused: it also means 'it follows' and 'comes after' in reports; the rule went into the `is` of «нужно», not «должен», since «следует обновить зависимость» names no actor (owner question 3).
- U4 «не может» (change): taken — «не может» now names inability only and sends a prohibition to «нельзя», «не допускается» or the negative imperative.
- U5 «прямое обращение к читателю» (change): taken — 8.2.3.9 prescribes the plural imperative and bars the singular; three typical singular forms barred (owner question 7).
- U6 «глагол в начале шага инструкции» (new): taken — construction, standing norm (8.2.3.9); no literal form, so `not` is empty.
- U7 «вид глагола в повелительном наклонении» (new): taken — merged with N41 on a prohibition in a step; standing proposal, since 8.2 prescribes no aspect; «ни в коем случае не» is its one literal form.
- U8 «действительный залог с названным деятелем» (change): taken — added to «действительный залог с названным деятелем», which 8.2.3.3 and 8.2.3.13 make a norm.
- U9 «предупреждение: условие, команда, риск» (new): taken — construction, standing norm (8.2.7); the two labels have their own entries (U19, U20).
- U10 «полный перечень или «например»» (new): taken — construction, standing proposal: 8.2.3.15 bars omissions that distort the sense, yet the standard itself writes «и т. п.»; six spellings barred.
- U11 «полное слово вместо графического сокращения» (new): taken — construction, standing proposal; six common abbreviations barred that GOST R 2.105 allows, so the bar is our choice.
- U12 «прямое утверждение без пустого вводного оборота» (change): taken — five openers added to «прямое утверждение без пустого вводного оборота»; an example in 8.2.6.1 removes such an opening.
- U13 «названный предмет вместо «соответствующий»» (new): taken — merged with A7 and N4 into one construction, norm of 8.2.5.4; the bare forms of the adjective stay unbarred (see A7).
- U14 «короткое именное словосочетание без цепочки родительных падежей» (change): taken — the threshold and the abbreviation rule added; 8.2.3.10 makes the entry a norm.
- U15 «шаги в порядке выполнения» (new): taken — construction, standing norm (8.2.5.2); `not` is empty.
- U16 «затем» (new): taken — approved for the next step, with «после чего» barred; standing proposal, since 8.2.3.12 asks for a conjunction without naming one.
- U17 «потом» (change): taken — «потом» narrowed to 'at a later time'; «в дальнейшем», «в последующем» barred.
- U18 «название элемента вместо слов «кнопка» и «ссылка»» (new): changed — taken as a norm of 8.2.3.18; bare «по ссылке» refused, since «передача по ссылке» is pass by reference; «нажмите на ссылку» left out as rare.
- U19 «Предупреждение» (new): taken — label entry; the standard's own example labels a warning «Внимание!», but a label that names the kind serves one sense.
- U20 «Примечание» (new): taken — label entry; «Замечание» also names a reviewer's remark.
- U21 ««который» с предлогом вместо «где»» (new): changed — taken as a proposal; «функция, где», «задача, где» and «условия, где» dropped, because a place in code reads as a place and «условия» takes «при которых» in `is`; «случай, где», «ситуация, где», «версия, где» kept.
- U22 «так как» (change): taken — four openers added to «так как».
- U23 «без пустого существительного перед отглагольным» (change): changed — «перед началом», «после окончания», «по окончании» taken, joined by A55; «в процессе» refused, since «в процессе nginx» names an OS process.
- U24 «на основе» (new): taken — approved for 'built from'; three twins barred.
- U25 «некоторые» (new): taken — approved for 'some'; the phrases with «определённый» barred, the commonest also in its е-spelling; the bare adjective stays, the participle of «определить» in its code sense.
- U26 «русские обозначения единиц величин» (new): changed — taken as a proposal, since 8.2.4.6 concerns units in a translation; «ms» refused (a case-blind matcher fires on «MS»), «KB» (a knowledge base), «sec» (fires inside option names); «MB», «GB» kept.
- U27 «для» (change): changed — the narrowing of «для» taken and its example replaced; «для запуска», «для выполнения», «для проведения» refused, as the first review refused «для устранения»: each is one instance of a pattern that the verbal-noun construction and «чтобы» cover.
- U28 «завершиться с ошибкой» (new): changed — approved with the crash forms; the bare forms of «упал» went to the construction «исход запуска словом с одним значением», since «упал» also names a falling value and has no one replacement.
- U29 «обходное решение» (new): taken — standing proposal under the jargon rule of 8.2.3.5, as the first review set for the jargon rule of GOST R 2.105 5.2.3.
- U30 «пройти» (new): changed — merged with N11; «позеленел*», «покраснел*» barred; bare «зелёный», «красный» refused, since a report on an interface names real colors.
- U31 «передать» (new): taken — «передать» is the code term for the act.
- U32 «внутри» (new): taken — taken as proposed.
- U33 «без дополнительной настройки» (new): taken — `is` takes the sense 'with default settings'.
- U34 «вызвать» (new): taken — «вызвать» keeps 'call', and a cause went to «привести к».
- U35 «сборка» (new): taken — merged with N45 into «сборка»; the forms of «билд» listed one by one, since «билд*» would fire on «билдер», the design pattern.
- U36 «перезапустить» (new): taken — taken as proposed.
- U37 «слить» (new): changed — «слить» approved with nothing barred: «смержить» and «мерж» are daily words of the trade and go to the owner with the other loanwords (question 1).
- U38 «проверить» (change): taken — four forms added to «проверить».
- U39 «использовать» (change): changed — merged with N38; forms listed, since «юза*» would fire on «юзабилити», a term of the trade.

### Proposals from the words STE approves

- A0 «проверить» (change): taken — «проверить» now names a check by a run, a measurement or a comparison, and sends a reading to «прочитать» and a test run to «протестировать».
- A1 «нельзя» (new): changed — approved for a prohibition with an imperfective infinitive; «не следует» refused, it also means 'does not follow'.
- A2 «нужно» (change): changed — «требуется» taken into «нужно»; «следует» refused as a barred word for its sense 'it follows', its rule written into the `is` of «нужно» (owner question 3).
- A3 «возможно» (new): changed — merged with N2 into «возможно»; «может быть» refused, since «поле может быть пустым» is the approved «может»; «наверное» and «предположительно» moved to «вероятно».
- A4 «исход запуска словом с одним значением» (new): changed — taken as a construction with N9 and N10; «зафейл*» moved to «пройти», «крашн*» to «завершиться с ошибкой»; «завершился успешно» no longer named as an approved phrase.
- A5 «определить» (new): taken — merged with N13; the word keeps the definition and the code sense and stays unbarred, as the brief asks.
- A6 «найти» (change): taken — merged with N14; «выявить причину» covered by «выявить».
- A7 «названный предмет вместо «соответствующий»» (new): changed — merged into the construction on «соответствующий»; the bare forms refused, since with a complement the word has the one sense 'matching'.
- A8 «заданный» (new): refused — barring «определённый» fires on its code sense 'defined' («переменная не определена»); 'specified' is the participle of «задать»; the phrases in the sense 'some' went to «некоторые» (U25).
- A9 «думать» (new): changed — taken; «считаем» dropped, since explanations of algorithms count with it.
- A10 «ошибка» (change): changed — «погрешность» named in the `is` of «ошибка»; sending a reported error to «сообщение об ошибке» refused, since «обработка ошибок» and «вернуть ошибку» are code terms (owner question 1).
- A11 «поэтому» (change): changed — «следовательно» taken; «таким образом» refused, as in the first review, because «настройте таким образом, чтобы…» is common in instructions; «тем самым» refused, it means 'thereby'.
- A12 «вероятно» (new): changed — merged with N3; «наверняка» refused, it also means 'for certain'.
- A13 «проблема» (new): changed — approved; «ишью» refused, since a tracker item is not a problem and its Russian name is unsettled.
- A14 «заключение» (new): changed — approved with «пришли к выводу», «можно сделать вывод» barred; «вывод:», «выводы:» refused, since «вывод» is approved for output (N48).
- A15 «правильный» (change): changed — «нормально», «штатно», «надлежащ*», «должным образом» taken; «валидный», «невалидный» refused: «валидный токен» is «действительный», not «правильный» (owner question 2).
- A16 «обычный» (new): changed — approved with «как правило»; the forms of «нормальный» refused, since «нормальная форма» and «нормальное распределение» are terms.
- A17 «такой же» (new): taken — merged with N55; `is` names «похожий» for 'similar', so the writer chooses.
- A18 «частота числом» (new): changed — merged with N26; «стабильно» refused, since «стабильная версия» and «работает стабильно» name stability.
- A19 «записать» (new): refused — «зафиксировать» is the Russian Git book's verb for a commit and also means 'pin a version'; barring it waits on owner question 1, and «записать» would bar nothing else.
- A20 «отключить» (new): taken — taken as proposed.
- A21 «удалить» (change): taken — forms merged with N58 into «удалить», whose `is` now names «отключить».
- A22 «включить» (new): changed — merged with N43; bare «активир*» refused, since one activates a virtual environment or a license; three phrases barred instead.
- A23 «оставить» (new): taken — taken as proposed.
- A24 «задать» (new): taken — merged with N15; «установить» now sends a value to «задать».
- A25 «применить» (new): taken — «применить» takes 'make take effect', the code sense of applying a patch.
- A26 «запустить» (new): taken — merged with N16.
- A27 «мы» (new): taken — taken as proposed.
- A28 «прочитать» (new): changed — the forms of «просмотреть» taken; «считывать», «считывание» refused, the term for a device or a program reading data.
- A29 «подсчитать» (new): refused — «посчитать» means count, compute and judge, so its bar has no one replacement, and «подсчитать» alone controls nothing.
- A30 «примерно» (change): changed — «около», «в районе» taken; «порядка» refused, it fires on «порядка выполнения»; «где-то» refused, it means 'somewhere'.
- A31 «связка с одним отношением» (new): taken — construction with three typical forms.
- A32 «привести к» (new): changed — merged with N30; «обусловлен*» moved to «из-за»; `is` keeps «привести к типу» as the term of type conversion.
- A33 «почти» (new): taken — merged with N36; `is` names «на практике».
- A34 «важный» (new): changed — merged with N23; «имеет значение» refused, since «поле имеет значение null» names a value.
- A35 «достаточно» (new): taken — merged with N39 («достаточный»).
- A36 «каждый» (new): refused — «любой» also means 'any single one' («принимает любое значение», «в любом случае»), with no approved replacement, and «каждый» alone controls nothing.
- A37 «только» (new): taken — `is` sends the sense 'extremely' to the intensifier rule.
- A38 «другой» (new): changed — the forms of «иной» taken; «отличный от» refused, since with «от» it has the one sense 'different from'.
- A39 «способ» (new): changed — merged with N20, approved with nothing barred; «методологи*» refused, the name of a system of methods.
- A40 «этап» (new): changed — «стадия» taken; «фаза» refused, a build-tool lifecycle phase and an electrical phase.
- A41 «изменить» (change): changed — merged with N17; «поменять», «модифицир*» taken; «доработ*» refused, since «доработка» is the trade's name for a change request.
- A42 «когда» (change): taken — taken as proposed.
- A43 «пропустить» (new): taken — taken as proposed.
- A44 «ждать» (new): changed — two phrases taken under the perfective term «подождать»; «в ожидании» refused, the name of a pending status.
- A45 «проконтролировать» (change): taken — taken as proposed.
- A46 «предотвратить» (new): taken — taken as proposed.
- A47 «диапазон «с … по …»» (new): taken — merged with N8 into «диапазон с явными границами».
- A48 «необязательный» (new): taken — taken as proposed.
- A49 «сообщить» (new): changed — merged with N32; «уведомить», «уведомлять» refused, since code notifies subscribers and observers.
- A50 «дать» (new): taken — merged with N51.
- A51 «есть» (change): taken — merged with N46.
- A52 «факт вместо оценки» (change): changed — merged with N22; «эффективный», «эффективно» taken; «оптимальный», «оптимально» refused, terms of optimization and of algorithm analysis.
- A53 «измерить» (new): changed — «померить», «произвести измерение», «провести замер» taken; «замерить», «замер» left to the owner (question 1).
- A54 «соблюдать» (new): taken — under the perfective term «соблюсти».
- A55 «после» (new): changed — no «после» entry: the three forms are empty nouns before a verbal noun, so they joined that construction (U23); «по факту» refused, it also means 'in fact'.
- A56 «сразу» (change): changed — the three forms moved to the new «быстро» (N54), since «оперативно» means 'promptly', not 'without delay'.
- A57 «напрямую» (new): taken — taken as proposed.
- A58 «хотя» (new): taken — taken as proposed.
- A59 «исправить» (change): taken — merged with N57.

### Proposals from the words STE does not approve

- N0 «нужно» (change): changed — «требуется», «нуждается в», «нуждаются в» taken; «следует» refused as a barred word (see A2); «следовало бы» moved to the construction on «бы» (N1).
- N1 «изъявительное наклонение вместо «бы»» (new): taken — three typical forms.
- N2 «возможный» (new): changed — merged into «возможно» (A3), where «потенциальн*» and «не исключено» are barred.
- N3 «вероятно» (new): taken — merged with A12.
- N4 «назвать предмет вместо «соответствующий»» (new): taken — merged into the construction on «соответствующий» (U13).
- N5 «значение рядом с предметом вместо «соответственно»» (new): taken — a construction gives «соответственно» its own rule; the first review kept it out of the empty openers because it means 'respectively', which this rule repairs.
- N6 «конкретный глагол вместо «обеспечить»» (new): taken — verb forms listed, so «программное обеспечение» stays.
- N7 «протестировать» (new): taken — taken as proposed.
- N8 «диапазон с явными границами» (new): taken — merged with A47 into «диапазон с явными границами».
- N9 «результат вместо «успешно»» (new): changed — «успешно» taken into the construction on run outcomes; the adjective forms refused, since «успешные ответы» names the HTTP 2xx class.
- N10 «симптом вместо «сбой»» (new): changed — merged into the construction on run outcomes; its phrases with «упал» are covered by the bare forms, «крашнул*» moved to «завершиться с ошибкой», «некорректная работа» dropped.
- N11 «не пройти» (new): changed — merged into «пройти» (U30).
- N12 «правильный» (change): changed — «надлежащ*», «должным образом» taken; «неверн*» refused, since «верный» is neither approved nor barred; «валидный» refused (owner question 2).
- N13 «определить» (new): taken — merged with A5.
- N14 «найти» (change): changed — the forms of «выявить» and «определить причину» taken; «диагностировать» refused, it names an investigation, not its result.
- N15 «задать» (new): taken — merged with A24.
- N16 «запустить» (new): taken — merged with A26.
- N17 «изменить» (change): taken — merged with A41.
- N18 «предложить действие вместо «рассмотреть возможность»» (new): taken — taken as proposed.
- N19 «изменённая величина вместо «оптимизировал»» (new): changed — taken with the phrases on performance; «оптимизировал» refused, the verb of a term of the trade.
- N20 «способ» (new): changed — merged into «способ» (A39); «техника» refused, it also names equipment («вычислительная техника»).
- N21 «без усилителя» (change): changed — taken; «масштабный» refused, since «масштабный коэффициент» is a scale factor.
- N22 «факт вместо оценки» (change): changed — «тщательно», «эффективнее» taken; «оптимальный» refused, as the proposal's own reason says.
- N23 «важный» (new): taken — merged with A34.
- N24 «основной» (new): refused — the listed forms fire on «ключевые слова», «ключевых полей» and «ключевую пару», which are code terms.
- N25 «первоначальный» (new): taken — taken as proposed.
- N26 «интервал или число запусков вместо «периодически»» (new): taken — merged with A18 into «частота числом».
- N27 «прямое утверждение без пустого вводного оборота» (change): changed — «очевидно, что», «по сути», «в той или иной степени» taken; bare «очевидно» refused («это не очевидно» is a statement), «как видно» points to a source, «в конечном итоге» also means 'eventually'.
- N28 «простой предлог вместо отыменного» (change): changed — «в рамках», «на предмет» taken; «в разрезе» refused, the analytics term for a breakdown by a dimension.
- N29 «поэтому» (change): changed — «следовательно», «исходя из этого» taken; «таким образом» refused (see A11).
- N30 «привести к» (new): taken — merged with A32; the forms of «повлечь» go under two prefixes.
- N31 «из-за» (change): changed — «обусловлен*» taken; «в силу» refused, as in the first review, since it fires on «вступить в силу».
- N32 «сообщить» (new): taken — merged with A49.
- N33 «не уверен» (new): taken — taken as proposed.
- N34 «подтвердить» (new): taken — taken as proposed.
- N35 «примерно» (change): changed — «ориентировочно», «в районе» taken; «порядка» refused (fires on «порядка выполнения»), «плюс-минус» refused, it states a tolerance.
- N36 «почти» (new): taken — merged with A33.
- N37 «полный» (new): taken — taken as proposed.
- N38 «использовать» (change): taken — merged with U39.
- N39 «достаточный» (new): taken — merged into «достаточно» (A35).
- N40 «нужный» (new): refused — «релевантный» is the term of information retrieval («релевантные документы»), daily for engineers who work on search.
- N41 «запрет через «не» с повелительным наклонением» (new): changed — merged into the construction on the imperative aspect (U7); «нельзя» is approved in its own entry, «не следует» also means 'does not follow', «запрещается» went to «не допускается».
- N42 «параметр» (new): taken — `is` also names an argument a function declares, the code sense.
- N43 «включить» (new): taken — merged with A22.
- N44 «добавить» (new): changed — «добавить» approved with nothing barred: «внедрить» stays for dependency injection.
- N45 «собрать» (new): taken — merged into «сборка» (U35).
- N46 «есть» (change): taken — merged with A51.
- N47 «показать» (change): changed — the forms of «свидетельствовать» taken; the forms of «отобразить» refused, since code maps keys to values and files into memory with it.
- N48 «вывод» (new): taken — approved in its code sense, as the brief asks.
- N49 «трудный» (new): taken — taken as proposed.
- N50 «согласованный» (new): taken — taken as proposed.
- N51 «дать» (new): taken — merged with A50.
- N52 «помочь» (change): taken — taken as proposed.
- N53 «влиять» (new): taken — under the perfective term «повлиять».
- N54 «быстро» (new): taken — also holds the forms of A56.
- N55 «такой же» (new): taken — merged with A17.
- N56 «если» (change): changed — «в случае ошибки», «в случае отказа» taken; bare «в случае» refused, since «в случае с PostgreSQL» means 'as for', not a condition.
- N57 «исправить» (change): changed — merged with A59; «поправить», «устранить ошибку» and the forms of «починить» taken; «устранить проблему» refused, a problem is solved, not fixed.
- N58 «удалить» (change): taken — merged with A21.
- N59 «небольшой» (new): taken — taken as proposed.

### Decisions taken by default

- **Code terms.** These words keep their code sense: «вывод» (output), «определить» (define), «вызвать» (call), «включить» (enable), «применить» (apply a patch), «пропустить» (skip a test), «передать» (pass a value), «параметр» (a function's parameter as well). These stay unbarred for the same reason: «в процессе», «по ссылке», «активировать», «отобразить», «порядка», «оптимальный», «оптимизировать», «ключевой», «релевантный», «внедрить», «уведомить», «имеет значение», «определённый», «считывать», «фаза», «доработка», «нормальный», «успешный», «зафиксировать», and «юзабилити» and «билдер», which a prefix would have caught.
- **A second sense.** A barred word keeps its bar when its second sense is rare in these texts and the entry's `is` names the word for it: «практически» («на практике»), «аналогичный» («похожий»), «убрать» («отключить»), «около» («рядом с»), «поменять» («заменить»), «исключительно» (an intensifier to drop). Where the second sense is common, the word stays unbarred: «таким образом», «следует», «по факту», «где-то», «любой», «наверняка» and a bare «в случае». A barred word whose replacement depends on the context lives in a construction, as «осуществл*» already did: «упал», «соответственно», «при этом», «обеспечить».
- **Prohibition.** «нельзя» is approved for a prohibition with an imperfective infinitive, «не допускается» keeps a prohibition in a requirement, a step takes «не» with the imperfective imperative, and «не может» names inability only. This is part of owner question 3.
- **Overlapping forms.** As in the first review, a specific phrase lives in its word entry and the general form in its own entry. New pairs of this kind include «тест упал» in «пройти» with «упал» in the construction on run outcomes, «предоставить информацию» in «сообщить» with «предоставить» in «дать», and «наблюдается рост» in «вырасти» with «наблюдается» in «есть».
- **Approved words inside barred phrases.** The first review removed some barred phrases because they hold an approved word, which it said the page builder masks, yet the draft kept others («провести анализ», «не может не»). I refused no proposal on that ground alone, except where the first review had set the precedent (U27). After this pass, 36 barred phrases hold the term of a word entry; whether the builder masks them is to be checked in the builder.
- **Spellings.** A phrase with ё has an е-spelling only where the proposal gave both, or for the commonest phrase («при определенных условиях»); whether the builder folds ё into е decides whether the rest need one.
- **Order and form.** The 84 new entries follow the 128 of the first review, constructions first. A verb term is the perfective form with both aspects in `is`, as the first review set («подождать / ждать», «соблюсти / соблюдать», «повлиять / влиять»); «думать» has no perfective pair in its sense. No entry carries a `from` field or a quotation of STE or of the standard.

## The owner's answers

On 2026-12-16 the owner took the recommended option of each open question. Entries changed by an answer carry the source key `owner-2026-12-16`.

1. **Loanwords of the trade.** The nouns that name things in the engineer's tools are approved: «коммит», «лог», «релиз», «тест-кейс», «мерж-реквест». The jargon verbs are barred: «задеплоить» → «развернуть», «смержить» → «слить», «замерить» → «измерить». «баг» is barred → «дефект», and «ошибка» names the error a program reports. «журнал» narrows to a record kept for audit or recovery, and «выпуск» to the act of publishing a version.
2. **«верифицировать», «валидировать», «идентифицировать», «валидный».** They stay unbarred as words of established terms.
3. **Modal words.** One word for each modality, as the vocabulary holds them: «нужно», «не допускается», «нельзя» with an imperfective infinitive, and «обычно».
4. **«является».** Not barred: it marks register and causes no misreading.
5. **«корректный».** Not barred: it is established in engineering usage. The bars of «нормально», «штатно» and «надлежащим образом» stay.
6. **«отзыв».** It keeps both senses, feedback and revocation.
7. **Address.** «вы» and the plural imperative, as ГОСТ Р 58049-2017 8.2.3.9 prescribes.
