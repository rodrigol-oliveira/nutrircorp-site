"""Gera a página inicial nos 3 idiomas: index.html (pt-BR), en/index.html e es/index.html.

Uso:  python _gerador/gerar.py      (rodar na pasta site-nutricionista)
Edite os textos aqui, nunca direto nos index.html gerados. A pasta começa com "_" e por isso
não é publicada pelo GitHub Pages.
"""
import json
import urllib.parse
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# muda a cada geração: força o navegador a baixar o estilo novo
import hashlib
VERSAO_CSS = hashlib.md5((RAIZ / "estilo.css").read_bytes()).hexdigest()[:8]
SITE = "https://nutrircorp.com.br"
WHATS = "5511947055037"
URLS = {"pt": f"{SITE}/", "en": f"{SITE}/en/", "es": f"{SITE}/es/"}
HREFLANG = {"pt": "pt-BR", "en": "en", "es": "es"}
ROTULO_IDIOMA = {"pt": "Português", "en": "English", "es": "Español"}

ICONE_WHATS = ('<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 '
               '18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 '
               '1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 '
               '0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>')
ICONE_CASA = '<svg viewBox="0 0 24 24"><path d="M12 3 2 11h3v9h5v-6h4v6h5v-9h3L12 3Z"/></svg>'
ICONE_INSTA = ('<svg viewBox="0 0 24 24"><path d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9a5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 '
               '7.5 2Zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4h-9ZM12 7a5 5 0 1 1 0 10 5 5 0 0 '
               '1 0-10Zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm5.3-3.3a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4Z"/></svg>')
ICONE_GLOBO = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm6.9 6h-3a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8ZM12 '
               '4a13.8 13.8 0 0 1 1.9 4h-3.8A13.8 13.8 0 0 1 12 4ZM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3Zm.8 2h3a15.7 15.7 0 0 0 1.4 '
               '3.6A8 8 0 0 1 5.1 16Zm3-8h-3a8 8 0 0 1 4.4-3.6A15.7 15.7 0 0 0 8.1 8ZM12 20a13.8 13.8 0 0 1-1.9-4h3.8A13.8 13.8 0 0 1 12 20Zm2.3-6H9.7a14.7 '
               '14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4Zm.3 5.6a15.7 15.7 0 0 0 1.3-3.6h3a8 8 0 0 1-4.3 3.6Zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 '
               '0 4h-3.4Z"/></svg>')


def wa(texto: str) -> str:
    return f"https://wa.me/{WHATS}?text=" + urllib.parse.quote(texto)


# ------------------------------------------------------------------------------------------------ textos
T = {
"pt": dict(
    titulo="Sarah Oliveira · Nutricionista · Nutrição clínica online e em domicílio",
    descricao=("Sarah Oliveira, nutricionista (CRN-3 89137), pós-graduada em Nutrição Clínica, com mais de 8 anos de experiência "
               "hospitalar. Consultas online para o Brasil e o exterior e em domicílio em São Paulo, "
               "com cuidado especial para a pessoa idosa."),
    og_desc="Nutrição clínica online para o Brasil e o exterior e em domicílio em São Paulo, com cuidado especial para a pessoa idosa.",
    og_locale="pt_BR", ld_desc="Nutrição clínica online e em domicílio, com cuidado especial para a pessoa idosa.",
    pular="Pular para o conteúdo", marca_aria="Sarah Oliveira, Nutricionista, CRN-3 89137 — início",
    logo_alt="Sarah Oliveira · Nutricionista · CRN-3 89137", nav_aria="Seções do site",
    menu="Menu", nav=[("para-quem", "Para quem"), ("como-funciona", "Como funciona"), ("sobre", "Sobre"),
         ("empresas", "Empresas"), ("artigos", "Artigos"), ("perguntas", "Dúvidas"), ("contato", "Contato")],
    agendar="Agendar", wa_msg="Olá, Sarah! Vim pelo site e gostaria de agendar uma consulta.",
    wa_empresa="Olá, Sarah! Represento uma empresa e gostaria de conversar sobre palestras ou programas de nutrição.",
    eyebrow="Nutrição clínica online e em domicílio",
    h1="Cuidado nutricional para envelhecer com <em>autonomia</em> e prazer de comer",
    lead=("Atendimento online para o Brasil e o exterior e em domicílio em São Paulo, com a experiência de mais de 8 anos em "
          "hospitais: para pessoas idosas, para quem está se recuperando de uma internação e para quem convive com doenças crônicas."),
    bt_whats="Agendar pelo WhatsApp", bt_conhecer="Conhecer o atendimento",
    local="Online para o Brasil e o exterior · Em domicílio em toda São Paulo",
    foto_alt="Sarah Oliveira, nutricionista, de jaleco branco, sorrindo",
    pq_eyebrow="Para quem é", pq_h2="Quando procurar uma nutricionista clínica",
    pq=["Perda de peso ou de apetite, ou a sensação de que a comida já não tem o mesmo gosto",
        "Perda de força: dificuldade para levantar da cadeira, subir escadas ou carregar sacolas",
        "Dificuldade para mastigar ou engolir alguns alimentos",
        "Alimentação por sonda: orientação do preparo, dos horários e dos cuidados em casa",
        "Doença renal, diabetes, pressão alta, osteoporose e outras condições crônicas",
        "Recuperação depois de uma internação ou cirurgia, com perda de peso ou de força",
        "Pessoas acamadas ou com dificuldade para sair de casa",
        "Uso de vários medicamentos que mexem com o apetite ou com o intestino",
        "Familiares e cuidadores, inclusive os que moram longe, que precisam de orientação para o dia a dia"],
    pq_nota="O acompanhamento nutricional caminha junto com o médico e a equipe que já cuidam da pessoa.",
    sc_eyebrow="Você sabia?", sc_h2="O que é sarcopenia",
    sc_p1=("Sarcopenia é a perda de <strong>massa e de força muscular</strong> que pode acontecer com o envelhecimento. "
           "Ela aumenta o risco de quedas e pode tirar a independência nas tarefas simples do dia a dia."),
    sc_p2=("A alimentação faz parte do cuidado, junto com a atividade física orientada. Na consulta, avaliamos pontos como "
           "a quantidade de proteína e como ela se distribui nas refeições, a energia que o corpo recebe, a vitamina D e a hidratação."),
    sc_sinais_t="Sinais que merecem atenção:",
    sc_sinais=["levantar da cadeira só com apoio dos braços", "caminhar mais devagar ou cansar mais rápido",
               "roupas mais folgadas sem ter feito dieta", "quedas ou tropeços mais frequentes"],
    sc_fim="Percebeu algum desses sinais? Converse com o médico e procure uma avaliação nutricional.",
    sc_alt="Mesa de atendimento com adipômetro e o Código de Ética do Nutricionista",
    cf_eyebrow="Como funciona", cf_h2="Um cuidado em cinco passos",
    passos=[("Acolhimento", "Escuta da história, da rotina, das preferências e das preocupações da família."),
            ("Avaliação nutricional", "Medidas corporais, exames, hábitos alimentares e sinais de perda de força."),
            ("Plano alimentar", "Um plano possível de seguir, que respeita gostos, orçamento e a forma de mastigar."),
            ("Receitas e adaptações", "Preparações práticas, texturas adequadas e ideias para quem tem pouco apetite."),
            ("Acompanhamento", "Retornos para ajustar o plano e espaço para as dúvidas do paciente e de quem cuida.")],
    sb_eyebrow="Sobre mim", sb_h2="Olá, eu sou a Sarah", sb_alt="Sarah Oliveira sentada, sorrindo",
    sb_p1=("Sou nutricionista (CRN-3 89137), pós-graduada em Nutrição Clínica, com mais de 8 anos de experiência em hospitais "
           "como o HCor, o Hospital Santa Marcelina e a UTI do Hospital Jardim Helena. Foi lá que aprendi a cuidar de pacientes "
           "complexos, com alimentação por sonda, doença renal e recuperação de internações, e descobri minha paixão: a pessoa idosa."),
    sb_p2=("Hoje levo essa experiência para a casa do paciente e para as consultas online. "
           "Acredito que comer bem precisa caber na vida real: na história, no paladar e na rotina de cada um. Por isso, trago a "
           "família e os cuidadores para perto do cuidado e construo, junto com o paciente, um caminho possível para manter a força, "
           "a disposição e o prazer à mesa."),
    em_eyebrow="Para empresas", em_h2="Nutrição e envelhecimento saudável para equipes",
    em_intro="Levo a experiência clínica para empresas no Brasil e no exterior, online.",
    em=[("Palestras e workshops", "Envelhecimento saudável, sarcopenia e alimentação para manter a força e a energia ao longo da vida."),
        ("Programas de bem-estar", "Conteúdo e acompanhamento nutricional online para colaboradores, adaptados à cultura da empresa."),
        ("Apoio a quem cuida", "Orientação para colaboradores que cuidam de pais idosos, inclusive à distância."),
        ("Instituições de cuidado", "Capacitação de equipes de casas de repouso, cuidadores e serviços de atenção domiciliar.")],
    em_bt="Falar sobre um projeto",
    ar_eyebrow="Artigos", ar_h2="Para ler com calma", ler="Ler artigo →",
    artigos=[("artigos/sarcopenia/", "Sarcopenia: o que é, os sinais de alerta e o papel da alimentação",
              "Como perceber a perda de força muscular e como a alimentação entra no cuidado."),
             ("artigos/idoso-sem-apetite/", "Idoso sem apetite: causas comuns e o que a família pode fazer",
              "Por que o apetite diminui, quando a perda de peso preocupa e dicas para o dia a dia.")],
    fq_eyebrow="Perguntas frequentes", fq_h2="Dúvidas comuns sobre o atendimento",
    faq=[("Em quais regiões a Sarah atende em domicílio?",
          "Em toda a cidade de São Paulo. Em outras cidades e estados, o atendimento em domicílio também é possível, com agendamento "
          "antecipado, e as condições de deslocamento são combinadas caso a caso. Entre em contato pelo WhatsApp para saber mais."),
         ("Atende pacientes que moram fora do Brasil?",
          "Sim, online, com horários combinados conforme o fuso horário. Atendo também famílias "
          "brasileiras que moram no exterior e filhos que acompanham, de longe, os pais que vivem no Brasil. Sou nutricionista "
          "registrada no Brasil (CRN-3 89137); para quem mora em outro país, o acompanhamento é feito em conjunto com o médico local."),
         ("Atende pacientes com alimentação por sonda ou doença renal?",
          "Sim. Tenho mais de 8 anos de experiência hospitalar com esses pacientes. Em casa, oriento o tipo de dieta, o preparo, os "
          "horários e os cuidados do dia a dia, sempre em conjunto com o médico que acompanha o paciente."),
         ("Como funciona a consulta online?",
          "A consulta é feita por videochamada, com a mesma escuta e avaliação da consulta presencial. Um familiar ou cuidador pode "
          "participar para ajudar com o celular ou o computador e para tirar dúvidas."),
         ("A consulta online funciona para pessoas idosas?",
          "Funciona, e muitas vezes é a opção mais prática. Basta um celular, tablet ou computador com câmera. Um familiar ou cuidador "
          "pode ajudar com a ligação e participar da consulta, mesmo morando em outra cidade ou em outro país. Eu explico como medir peso "
          "e circunferências em casa e analiso os exames enviados antes da consulta."),
         ("Um familiar pode marcar a consulta?",
          "Sim. Muitas vezes quem entra em contato é um filho, uma filha ou o cuidador. O agendamento é feito pelo WhatsApp (11) 94705-5037."),
         ("O que é bom ter em mãos na primeira consulta?",
          "Exames de sangue recentes, a lista dos medicamentos e suplementos em uso, relatórios médicos, se houver, e uma ideia de como "
          "é a alimentação no dia a dia."),
         ("A nutricionista substitui o médico?",
          "Não. O acompanhamento nutricional complementa o cuidado do médico e da equipe que já acompanham a pessoa idosa, e as "
          "orientações são combinadas com eles quando necessário.")],
    ct_eyebrow="Agende sua consulta", ct_h2="Vamos conversar?",
    ct_p=("O agendamento é feito pelo WhatsApp. Pode ser a própria pessoa ou alguém da família. Atendo online, para o Brasil e o "
          "exterior, ou na casa do paciente, em São Paulo."),
    ct_bt="WhatsApp: (11) 94705-5037",
    formas_t="Formas de atendimento",
    formas=["Online, por videochamada, para o Brasil e o exterior", "Em domicílio em toda a cidade de São Paulo"],
    formas_obs="Outras cidades e estados: em domicílio com agendamento antecipado. Consulte as condições pelo WhatsApp.",
    idiomas_t="Idiomas", idiomas="Português, inglês e espanhol",
    rodape_local="Online para o Brasil e o exterior · Em domicílio em São Paulo",
    aviso="As informações deste site são educativas e não substituem a consulta individual.",
    seletor_aria="Idioma do site",
),
"en": dict(
    titulo="Sarah Oliveira · Clinical Nutritionist · Online clinical nutrition consultations",
    descricao=("Sarah Oliveira, registered nutritionist in Brazil (CRN-3 89137) with a postgraduate degree in Clinical Nutrition and "
               "over 8 years of hospital experience. Online consultations worldwide, with special "
               "care for older adults. Talks and wellbeing programmes for companies."),
    og_desc="Online clinical nutrition worldwide, with special care for older adults.",
    og_locale="en_GB", ld_desc="Online clinical nutrition and home visits in São Paulo, with special care for older adults.",
    pular="Skip to content", marca_aria="Sarah Oliveira, Nutritionist, CRN-3 89137 — home",
    logo_alt="Sarah Oliveira · Nutritionist · CRN-3 89137", nav_aria="Site sections",
    menu="Menu", nav=[("para-quem", "Who it's for"), ("como-funciona", "How it works"), ("sobre", "About"),
         ("empresas", "Companies"), ("perguntas", "FAQ"), ("contato", "Contact")],
    agendar="Book", wa_msg="Hello Sarah! I found your website and would like to book a consultation.",
    wa_empresa="Hello Sarah! I represent a company and would like to talk about nutrition talks or wellbeing programmes.",
    eyebrow="Clinical nutrition · Online worldwide",
    h1="Nutrition care to age with <em>autonomy</em> and the pleasure of eating",
    lead=("Online consultations wherever you live, and home visits in São Paulo, Brazil. "
          "Over 8 years of hospital experience caring for older adults, people recovering from a hospital stay and people "
          "living with chronic conditions."),
    bt_whats="Book on WhatsApp", bt_conhecer="How it works",
    local="Online worldwide · Home visits in São Paulo, Brazil",
    foto_alt="Sarah Oliveira, nutritionist, wearing a white coat and smiling",
    pq_eyebrow="Who it's for", pq_h2="When to see a clinical nutritionist",
    pq=["Weight loss or poor appetite, or feeling that food no longer tastes the same",
        "Loss of strength: difficulty getting up from a chair, climbing stairs or carrying shopping bags",
        "Difficulty chewing or swallowing some foods",
        "Tube feeding: guidance on preparation, timing and care at home",
        "Kidney disease, diabetes, high blood pressure, osteoporosis and other chronic conditions",
        "Recovery after a hospital stay or surgery, with weight or strength loss",
        "People who are bedridden or find it hard to leave home",
        "Taking several medicines that affect appetite or digestion",
        "Family members and carers, including those living far away, who need day-to-day guidance"],
    pq_nota="Nutrition care works alongside the doctor and the team already looking after the person.",
    sc_eyebrow="Did you know?", sc_h2="What is sarcopenia?",
    sc_p1=("Sarcopenia is the loss of <strong>muscle mass and strength</strong> that can happen with ageing. "
           "It increases the risk of falls and can take away independence in simple everyday tasks."),
    sc_p2=("Nutrition is part of the care, together with supervised physical activity. In the consultation we look at the amount "
           "of protein and how it is spread across meals, energy intake, vitamin D and hydration."),
    sc_sinais_t="Signs worth paying attention to:",
    sc_sinais=["needing the arms to get up from a chair", "walking more slowly or getting tired sooner",
               "clothes feeling looser without dieting", "more frequent falls or trips"],
    sc_fim="Noticed any of these signs? Talk to your doctor and ask for a nutritional assessment.",
    sc_alt="Consultation desk with a skinfold caliper and the Nutritionist's Code of Ethics",
    cf_eyebrow="How it works", cf_h2="Care in five steps",
    passos=[("Listening", "Getting to know the person's story, routine, preferences and the family's concerns."),
            ("Nutritional assessment", "Body measurements, lab tests, eating habits and signs of strength loss."),
            ("Eating plan", "A realistic plan that respects tastes, budget and the ability to chew."),
            ("Recipes and adaptations", "Practical dishes, suitable textures and ideas for people with little appetite."),
            ("Follow-up", "Regular reviews to adjust the plan, with room for questions from the patient and carers.")],
    sb_eyebrow="About me", sb_h2="Hello, I'm Sarah", sb_alt="Sarah Oliveira sitting and smiling",
    sb_p1=("I'm a registered nutritionist in Brazil (CRN-3 89137) with a postgraduate degree in Clinical Nutrition and over 8 years "
           "of experience in hospitals in São Paulo, such as HCor, Hospital Santa Marcelina and the ICU of Hospital Jardim Helena. "
           "That is where I learned to care for complex patients, with tube feeding, kidney disease and recovery after hospital stays, "
           "and where I found my passion: older adults."),
    sb_p2=("Today I bring this experience to online consultations and to home visits in São Paulo. "
           "I believe eating well has to fit real life: each person's story, taste and routine. That is why I bring family and carers "
           "closer and build, together with the patient, a realistic way to keep strength, energy and the pleasure of eating."),
    em_eyebrow="For companies", em_h2="Nutrition and healthy ageing for your team",
    em_intro="I bring clinical experience to companies in Europe, Brazil and worldwide, online.",
    em=[("Talks and workshops", "Healthy ageing, sarcopenia and eating to keep strength and energy throughout life."),
        ("Wellbeing programmes", "Online nutrition content and support for employees, adapted to your company's culture."),
        ("Support for working carers", "Guidance for employees who look after ageing parents, including from abroad."),
        ("Care organisations", "Training for care home teams, professional carers and home care services.")],
    em_bt="Talk about a project",
    ar_eyebrow="", ar_h2="", ler="", artigos=[],
    fq_eyebrow="Frequently asked questions", fq_h2="Common questions about the consultations",
    faq=[("Do you see patients who live outside Brazil?",
          "Yes, online, at times arranged around your time zone. I'm a registered nutritionist "
          "in Brazil (CRN-3 89137); for patients living in other countries, care is provided alongside their local doctor."),
         ("How does an online consultation work?",
          "It takes place by video call, with the same careful listening and assessment as an in-person visit. A family member or carer "
          "can join to help with the phone or computer and to ask questions."),
         ("Do online consultations work for older adults?",
          "Yes, and they are often the most practical option. All you need is a phone, tablet or computer with a camera. A family member "
          "or carer can help with the call and take part, even from another city or country. I explain how to measure weight and body "
          "circumferences at home and review the test results sent before the consultation."),
         ("Can a family member book the consultation?",
          "Yes. Very often it is a son, a daughter or a carer who gets in touch. Bookings are made on WhatsApp: +55 11 94705-5037."),
         ("Do you work with tube feeding or kidney disease?",
          "Yes. I have over 8 years of hospital experience with these patients. I give guidance on the type of diet, preparation, timing "
          "and daily care, always together with the patient's doctor."),
         ("Do you offer home visits?",
          "Yes, anywhere in the city of São Paulo, Brazil. Visits to other cities can be arranged in advance; please get in touch on "
          "WhatsApp to discuss the conditions."),
         ("What should I have ready for the first consultation?",
          "Recent blood tests, a list of the medicines and supplements being taken, medical reports if available, and an idea of what "
          "a typical day of eating looks like."),
         ("Does a nutritionist replace the doctor?",
          "No. Nutrition care complements the work of the doctor and the team already looking after the person, and advice is "
          "coordinated with them when needed.")],
    ct_eyebrow="Book a consultation", ct_h2="Let's talk",
    ct_p=("Bookings are made on WhatsApp, by the person or by a family member. Consultations are online, wherever you live, or at "
          "home in São Paulo, Brazil."),
    ct_bt="WhatsApp: +55 11 94705-5037",
    formas_t="How I work",
    formas=["Online by video call, worldwide", "Home visits anywhere in São Paulo, Brazil"],
    formas_obs="Times arranged around your time zone.",
    idiomas_t="Languages", idiomas="English, Portuguese and Spanish",
    rodape_local="Online worldwide · Home visits in São Paulo, Brazil",
    aviso="The information on this website is for education only and does not replace an individual consultation.",
    seletor_aria="Site language",
),
"es": dict(
    titulo="Sarah Oliveira · Nutricionista clínica · Consultas online de nutrición clínica",
    descricao=("Sarah Oliveira, nutricionista registrada en Brasil (CRN-3 89137), con posgrado en Nutrición Clínica y más de 8 años "
               "de experiencia hospitalaria. Consultas online en todo el mundo, con atención especial "
               "a las personas mayores. Charlas y programas de bienestar para empresas."),
    og_desc="Nutrición clínica online en todo el mundo, con atención especial a las personas mayores.",
    og_locale="es_ES", ld_desc="Nutrición clínica online y a domicilio en São Paulo, con atención especial a las personas mayores.",
    pular="Saltar al contenido", marca_aria="Sarah Oliveira, Nutricionista, CRN-3 89137 — inicio",
    logo_alt="Sarah Oliveira · Nutricionista · CRN-3 89137", nav_aria="Secciones del sitio",
    menu="Menú", nav=[("para-quem", "Para quién"), ("como-funciona", "Cómo funciona"), ("sobre", "Sobre mí"),
         ("empresas", "Empresas"), ("perguntas", "Preguntas"), ("contato", "Contacto")],
    agendar="Agendar", wa_msg="¡Hola, Sarah! Vi tu sitio web y me gustaría agendar una consulta.",
    wa_empresa="¡Hola, Sarah! Represento a una empresa y me gustaría hablar sobre charlas o programas de nutrición.",
    eyebrow="Nutrición clínica · Online en todo el mundo",
    h1="Cuidado nutricional para envejecer con <em>autonomía</em> y placer de comer",
    lead=("Consultas online, vivas donde vivas, y visitas a domicilio en São Paulo, Brasil. "
          "Más de 8 años de experiencia hospitalaria cuidando a personas mayores, a quienes se recuperan de una internación "
          "y a quienes conviven con enfermedades crónicas."),
    bt_whats="Agendar por WhatsApp", bt_conhecer="Cómo funciona",
    local="Online en todo el mundo · A domicilio en São Paulo, Brasil",
    foto_alt="Sarah Oliveira, nutricionista, con bata blanca, sonriendo",
    pq_eyebrow="Para quién es", pq_h2="Cuándo consultar a una nutricionista clínica",
    pq=["Pérdida de peso o de apetito, o la sensación de que la comida ya no tiene el mismo sabor",
        "Pérdida de fuerza: dificultad para levantarse de la silla, subir escaleras o cargar bolsas",
        "Dificultad para masticar o tragar algunos alimentos",
        "Alimentación por sonda: orientación sobre la preparación, los horarios y los cuidados en casa",
        "Enfermedad renal, diabetes, hipertensión, osteoporosis y otras condiciones crónicas",
        "Recuperación después de una internación o cirugía, con pérdida de peso o de fuerza",
        "Personas encamadas o con dificultad para salir de casa",
        "Uso de varios medicamentos que afectan el apetito o el intestino",
        "Familiares y cuidadores, incluso los que viven lejos, que necesitan orientación para el día a día"],
    pq_nota="El acompañamiento nutricional se hace junto con el médico y el equipo que ya cuidan a la persona.",
    sc_eyebrow="¿Sabías que…?", sc_h2="Qué es la sarcopenia",
    sc_p1=("La sarcopenia es la pérdida de <strong>masa y fuerza muscular</strong> que puede ocurrir con el envejecimiento. "
           "Aumenta el riesgo de caídas y puede quitar la independencia en las tareas simples del día a día."),
    sc_p2=("La alimentación es parte del cuidado, junto con la actividad física guiada. En la consulta evaluamos la cantidad de "
           "proteína y cómo se distribuye en las comidas, la energía que recibe el cuerpo, la vitamina D y la hidratación."),
    sc_sinais_t="Señales que merecen atención:",
    sc_sinais=["levantarse de la silla solo con apoyo de los brazos", "caminar más despacio o cansarse antes",
               "ropa más holgada sin haber hecho dieta", "caídas o tropiezos más frecuentes"],
    sc_fim="¿Notaste alguna de estas señales? Habla con tu médico y busca una evaluación nutricional.",
    sc_alt="Mesa de consulta con plicómetro y el Código de Ética del Nutricionista",
    cf_eyebrow="Cómo funciona", cf_h2="Un cuidado en cinco pasos",
    passos=[("Acogida", "Escucha de la historia, la rutina, las preferencias y las preocupaciones de la familia."),
            ("Evaluación nutricional", "Medidas corporales, análisis, hábitos alimentarios y señales de pérdida de fuerza."),
            ("Plan de alimentación", "Un plan posible de seguir, que respeta gustos, presupuesto y la forma de masticar."),
            ("Recetas y adaptaciones", "Preparaciones prácticas, texturas adecuadas e ideas para quien tiene poco apetito."),
            ("Seguimiento", "Consultas de control para ajustar el plan y espacio para las dudas del paciente y de quien cuida.")],
    sb_eyebrow="Sobre mí", sb_h2="Hola, soy Sarah", sb_alt="Sarah Oliveira sentada, sonriendo",
    sb_p1=("Soy nutricionista registrada en Brasil (CRN-3 89137), con posgrado en Nutrición Clínica y más de 8 años de experiencia "
           "en hospitales de São Paulo como HCor, Hospital Santa Marcelina y la UCI del Hospital Jardim Helena. Allí aprendí a cuidar "
           "a pacientes complejos, con alimentación por sonda, enfermedad renal y recuperación de internaciones, y descubrí mi pasión: "
           "las personas mayores."),
    sb_p2=("Hoy llevo esa experiencia a las consultas online y a las visitas a domicilio en São Paulo. "
           "Creo que comer bien tiene que caber en la vida real: en la historia, el paladar y la rutina de cada persona. Por eso acerco "
           "a la familia y a los cuidadores y construyo, junto con el paciente, un camino posible para mantener la fuerza, la energía "
           "y el placer en la mesa."),
    em_eyebrow="Para empresas", em_h2="Nutrición y envejecimiento saludable para equipos",
    em_intro="Llevo la experiencia clínica a empresas de Europa, América Latina y Brasil, online.",
    em=[("Charlas y talleres", "Envejecimiento saludable, sarcopenia y alimentación para mantener la fuerza y la energía a lo largo de la vida."),
        ("Programas de bienestar", "Contenido y acompañamiento nutricional online para colaboradores, adaptados a la cultura de la empresa."),
        ("Apoyo a quien cuida", "Orientación para colaboradores que cuidan a padres mayores, incluso a distancia."),
        ("Instituciones de cuidado", "Formación de equipos de residencias, cuidadores profesionales y servicios de atención a domicilio.")],
    em_bt="Hablar sobre un proyecto",
    ar_eyebrow="", ar_h2="", ler="", artigos=[],
    fq_eyebrow="Preguntas frecuentes", fq_h2="Dudas comunes sobre la atención",
    faq=[("¿Atiendes a pacientes que viven fuera de Brasil?",
          "Sí, online, con horarios acordados según tu zona horaria. Soy nutricionista registrada "
          "en Brasil (CRN-3 89137); para quienes viven en otro país, el acompañamiento se hace junto con su médico local."),
         ("¿Cómo funciona la consulta online?",
          "Se hace por videollamada, con la misma escucha y evaluación de una consulta presencial. Un familiar o cuidador puede "
          "participar para ayudar con el móvil o el ordenador y para resolver dudas."),
         ("¿La consulta online funciona para personas mayores?",
          "Sí, y muchas veces es la opción más práctica. Basta un móvil, tablet u ordenador con cámara. Un familiar o cuidador puede "
          "ayudar con la llamada y participar, aunque viva en otra ciudad u otro país. Explico cómo medir el peso y las circunferencias "
          "en casa y reviso los análisis enviados antes de la consulta."),
         ("¿Un familiar puede agendar la consulta?",
          "Sí. Muchas veces quien se pone en contacto es un hijo, una hija o el cuidador. La cita se agenda por WhatsApp: +55 11 94705-5037."),
         ("¿Atiendes casos de alimentación por sonda o enfermedad renal?",
          "Sí. Tengo más de 8 años de experiencia hospitalaria con estos pacientes. Oriento el tipo de dieta, la preparación, los horarios "
          "y los cuidados diarios, siempre junto con el médico del paciente."),
         ("¿Haces visitas a domicilio?",
          "Sí, en toda la ciudad de São Paulo, Brasil. Las visitas a otras ciudades se pueden organizar con antelación; escríbeme por "
          "WhatsApp para conversar sobre las condiciones."),
         ("¿Qué conviene tener a mano en la primera consulta?",
          "Análisis de sangre recientes, la lista de medicamentos y suplementos en uso, informes médicos si los hay y una idea de cómo "
          "es la alimentación en el día a día."),
         ("¿La nutricionista reemplaza al médico?",
          "No. El acompañamiento nutricional complementa el trabajo del médico y del equipo que ya cuidan a la persona, y las "
          "orientaciones se coordinan con ellos cuando es necesario.")],
    ct_eyebrow="Agenda tu consulta", ct_h2="¿Conversamos?",
    ct_p=("La cita se agenda por WhatsApp, por la propia persona o por alguien de la familia. Atiendo online, vivas donde vivas, "
          "o a domicilio en São Paulo, Brasil."),
    ct_bt="WhatsApp: +55 11 94705-5037",
    formas_t="Modalidades",
    formas=["Online, por videollamada, en todo el mundo", "A domicilio en toda la ciudad de São Paulo, Brasil"],
    formas_obs="Horarios acordados según tu zona horaria.",
    idiomas_t="Idiomas", idiomas="Español, portugués e inglés",
    rodape_local="Online en todo el mundo · A domicilio en São Paulo, Brasil",
    aviso="La información de este sitio es educativa y no reemplaza una consulta individual.",
    seletor_aria="Idioma del sitio",
),
}

ICONES_PASSOS = ["ic-acolhimento", "ic-avaliacao-icone", "ic-plano", "ic-receitas", "ic-duvidas"]
PONTOS = ["p1", "p2", "p3", "p4"]


def pagina(lang: str) -> str:
    t = T[lang]
    r = "" if lang == "pt" else "../"           # prefixo dos arquivos (img, css)
    wa_link = wa(t["wa_msg"])
    alternos = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{URLS[l]}">' for l in T) + \
        f'\n<link rel="alternate" hreflang="x-default" href="{URLS["en"]}">'
    ld_negocio = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": "Sarah Oliveira " + ("Nutricionista Clínica" if lang != "en" else "Clinical Nutritionist"),
        "alternateName": "Sarah Oliveira Nutricionista",
        "description": t["ld_desc"], "url": URLS[lang], "image": f"{SITE}/img/sarah-retrato.jpg",
        "telephone": "+55-11-94705-5037", "inLanguage": HREFLANG[lang],
        "areaServed": [{"@type": "City", "name": "São Paulo"}, {"@type": "Place", "name": "Online"}],
        "sameAs": ["https://www.instagram.com/sarah.nutrir/", "https://www.linkedin.com/in/saraholiveira-nutrir/"],
        "founder": {"@id": SITE + "/#sarah"},
    }
    ld_pessoa = {
        "@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#sarah",
        "name": "Sarah Oliveira", "url": URLS[lang], "image": f"{SITE}/img/sarah-retrato.jpg",
        "jobTitle": {"pt": "Nutricionista", "en": "Clinical Nutritionist", "es": "Nutricionista clínica"}[lang],
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "Registro profissional",
                          "name": "CRN-3 89137",
                          "recognizedBy": {"@type": "Organization",
                                           "name": "Conselho Regional de Nutricionistas da 3ª Região (CRN-3)"}},
        "knowsAbout": ["Nutrição clínica", "Nutrição da pessoa idosa", "Sarcopenia", "Nutrição enteral",
                       "Doença renal", "Desnutrição", "Disfagia"],
        "sameAs": ["https://www.instagram.com/sarah.nutrir/", "https://www.linkedin.com/in/saraholiveira-nutrir/"],
    }
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    nav = "\n".join(f'      <a href="#{i}">{n}</a>' for i, n in t["nav"])
    links = []
    for l in T:
        if l == lang:
            href, atual = "./", ' aria-current="true"'
        else:
            href, atual = ("../" if lang != "pt" else "") + ("" if l == "pt" else l + "/"), ""
        links.append(f'<a href="{href}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}" title="{ROTULO_IDIOMA[l]}"{atual}>{l.upper()}</a>')
    seletor = " ".join(links)
    pq = "\n".join(f'      <li><span class="ponto {PONTOS[i % 4]}"></span>{x}</li>' for i, x in enumerate(t["pq"]))
    sinais = "\n".join(f"        <li>{x}</li>" for x in t["sc_sinais"])
    passos = "\n".join(
        f'      <li><img src="{r}img/{ICONES_PASSOS[i]}.webp" alt="" width="240" height="240" loading="lazy">\n'
        f"        <h3>{h}</h3><p>{p}</p></li>" for i, (h, p) in enumerate(t["passos"]))
    empresas = "\n".join(
        f'      <li class="empresa-cartao"><span class="ponto {PONTOS[i % 4]}"></span><h3>{h}</h3><p>{p}</p></li>'
        for i, (h, p) in enumerate(t["em"]))
    artigos = ""
    if t["artigos"]:
        cartoes = "\n".join(
            f'      <a class="artigo-cartao" href="{r}{u}">\n        <span class="ponto {PONTOS[(i + 1) % 4]}"></span>\n'
            f'        <h3>{h}</h3>\n        <p>{p}</p>\n        <span class="ler">{t["ler"]}</span>\n      </a>'
            for i, (u, h, p) in enumerate(t["artigos"]))
        artigos = f'''<section class="secao secao-destaque" id="artigos">
  <div class="faixa">
    <p class="sobretitulo">{t["ar_eyebrow"]}</p>
    <h2>{t["ar_h2"]}</h2>
    <div class="artigos-lista">
{cartoes}
    </div>
  </div>
</section>

'''
    faq = "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    formas = "<br>".join(t["formas"])
    return f'''<!doctype html>
<html lang="{HREFLANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["titulo"]}</title>
<meta name="description" content="{t["descricao"]}">
<link rel="canonical" href="{URLS[lang]}">
{alternos}
<meta name="theme-color" content="#3F6B2A">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t["og_locale"]}">
<meta property="og:title" content="Sarah Oliveira · {"Nutritionist" if lang == "en" else "Nutricionista"}">
<meta property="og:description" content="{t["og_desc"]}">
<meta property="og:url" content="{URLS[lang]}">
<meta property="og:image" content="{SITE}/img/sarah-retrato.jpg">
<link rel="icon" type="image/png" href="{r}img/favicon.png">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Questrial&family=Great+Vibes&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}estilo.css?v={VERSAO_CSS}">
<script type="application/ld+json">
{json.dumps(ld_negocio, ensure_ascii=False, indent=1)}
</script>
<script type="application/ld+json">
{json.dumps(ld_faq, ensure_ascii=False, indent=1)}
</script>
<script type="application/ld+json">
{json.dumps(ld_pessoa, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<a class="pular" href="#conteudo">{t["pular"]}</a>

<header class="topo">
  <div class="faixa">
    <a href="#inicio" class="marca" aria-label="{t["marca_aria"]}">
      <img src="{r}img/logo-horizontal.webp" alt="{t["logo_alt"]}" width="900" height="229">
    </a>
    <nav class="menu-largo" aria-label="{t["nav_aria"]}">
{nav}
    </nav>
    <details class="menu-curto">
      <summary>{t["menu"]}</summary>
      <nav aria-label="{t["nav_aria"]}">
{nav}
      </nav>
    </details>
    <div class="idiomas" role="navigation" aria-label="{t["seletor_aria"]}">{seletor}</div>
    <a class="botao botao-pequeno" href="{wa_link}" target="_blank" rel="noopener">{t["agendar"]}</a>
  </div>
</header>

<main id="conteudo">

<section class="hero" id="inicio">
  <div class="faixa hero-grade">
    <div class="hero-texto">
      <p class="sobretitulo">{t["eyebrow"]}</p>
      <h1>{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      <div class="acoes">
        <a class="botao" href="{wa_link}" target="_blank" rel="noopener">
          {ICONE_WHATS}
          {t["bt_whats"]}</a>
        <a class="botao botao-claro" href="#como-funciona">{t["bt_conhecer"]}</a>
      </div>
      <p class="local">{t["local"]}</p>
    </div>
    <figure class="hero-foto">
      <picture>
        <source srcset="{r}img/sarah-retrato.webp" type="image/webp">
        <img src="{r}img/sarah-retrato.jpg" alt="{t["foto_alt"]}" width="900" height="1350">
      </picture>
    </figure>
  </div>
</section>

<section class="secao" id="para-quem">
  <div class="faixa">
    <p class="sobretitulo">{t["pq_eyebrow"]}</p>
    <h2>{t["pq_h2"]}</h2>
    <ul class="cartoes">
{pq}
    </ul>
    <p class="nota">{t["pq_nota"]}</p>
  </div>
</section>

<section class="secao secao-destaque" id="sarcopenia">
  <div class="faixa duas-colunas">
    <div>
      <p class="sobretitulo">{t["sc_eyebrow"]}</p>
      <h2>{t["sc_h2"]}</h2>
      <p>{t["sc_p1"]}</p>
      <p>{t["sc_p2"]}</p>
      <p class="sinais-titulo">{t["sc_sinais_t"]}</p>
      <ul class="sinais">
{sinais}
      </ul>
      <p>{t["sc_fim"]}</p>
    </div>
    <figure class="foto-arredondada">
      <img src="{r}img/avaliacao.webp" alt="{t["sc_alt"]}" width="900" height="1350" loading="lazy">
    </figure>
  </div>
</section>

<section class="secao" id="como-funciona">
  <div class="faixa">
    <p class="sobretitulo">{t["cf_eyebrow"]}</p>
    <h2>{t["cf_h2"]}</h2>
    <ol class="passos">
{passos}
    </ol>
  </div>
</section>

<section class="secao secao-sobre" id="sobre">
  <div class="faixa duas-colunas invertida">
    <figure class="foto-arredondada">
      <img src="{r}img/sarah-sentada.webp" alt="{t["sb_alt"]}" width="900" height="1350" loading="lazy">
    </figure>
    <div>
      <p class="sobretitulo">{t["sb_eyebrow"]}</p>
      <h2>{t["sb_h2"]}</h2>
      <p>{t["sb_p1"]}</p>
      <p>{t["sb_p2"]}</p>
      <img class="selo" src="{r}img/selo.webp" alt="" width="700" height="713" loading="lazy">
    </div>
  </div>
</section>

<section class="secao" id="empresas">
  <div class="faixa">
    <p class="sobretitulo">{t["em_eyebrow"]}</p>
    <h2>{t["em_h2"]}</h2>
    <p class="lead">{t["em_intro"]}</p>
    <ul class="empresas-lista">
{empresas}
    </ul>
    <a class="botao" href="{wa(t["wa_empresa"])}" target="_blank" rel="noopener">{t["em_bt"]}</a>
  </div>
</section>

{artigos}<section class="secao" id="perguntas">
  <div class="faixa faixa-estreita">
    <p class="sobretitulo">{t["fq_eyebrow"]}</p>
    <h2>{t["fq_h2"]}</h2>
    <div class="faq">
{faq}
    </div>
  </div>
</section>

<section class="secao secao-contato" id="contato">
  <div class="faixa contato-grade">
    <div>
      <p class="sobretitulo">{t["ct_eyebrow"]}</p>
      <h2>{t["ct_h2"]}</h2>
      <p>{t["ct_p"]}</p>
      <a class="botao botao-grande" href="{wa_link}" target="_blank" rel="noopener">{t["ct_bt"]}</a>
    </div>
    <ul class="contatos">
      <li><span class="ic" aria-hidden="true">{ICONE_CASA}</span>
        <div><strong>{t["formas_t"]}</strong><br>{formas}<br><span class="menor">{t["formas_obs"]}</span></div></li>
      <li><span class="ic" aria-hidden="true">{ICONE_INSTA}</span>
        <div><strong>Instagram</strong><br><a href="https://www.instagram.com/sarah.nutrir/" target="_blank" rel="noopener">@sarah.nutrir</a></div></li>
    </ul>
  </div>
</section>

</main>

<footer class="rodape">
  <div class="faixa rodape-grade">
    <img src="{r}img/logo-vertical.webp" alt="{t["logo_alt"]}" width="900" height="533" loading="lazy">
    <div>
      <p><strong>Sarah Oliveira</strong> · {"Nutritionist" if lang == "en" else "Nutricionista"} · CRN-3 89137</p>
      <p>{t["rodape_local"]}</p>
      <p class="aviso">{t["aviso"]}</p>
      <p class="aviso">© 2026 Sarah Oliveira</p>
    </div>
  </div>
</footer>

<a class="whats-flutuante" href="{wa_link}" target="_blank" rel="noopener" aria-label="{t["bt_whats"]}">
  {ICONE_WHATS}
</a>
</body>
</html>
'''


def sitemap() -> str:
    alt = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{URLS[l]}"/>' for l in T) + \
        f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{URLS["en"]}"/>'
    paginas = "\n".join(f"  <url><loc>{URLS[l]}</loc><lastmod>2026-12-11</lastmod>\n{alt}\n  </url>" for l in T)
    artigos = "\n".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-11</lastmod></url>" for u, _, _ in T["pt"]["artigos"])
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + paginas + "\n" + artigos + "\n</urlset>\n")


if __name__ == "__main__":
    for lang in T:
        destino = RAIZ / ("index.html" if lang == "pt" else f"{lang}/index.html")
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(pagina(lang), encoding="utf-8")
        print("gerado:", destino.relative_to(RAIZ))
    (RAIZ / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("gerado: sitemap.xml")
