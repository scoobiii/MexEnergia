<!--
GOS3
ARQUIVO: docs/11-ENGINEERING-DEMONSTRATORS-TIAC-CHILLER-DATAIX.md
RESPONSABILIDADE: especificação de programa para turbina, TIAC, chiller e DataIX
OWNER: MEX Energia / Engineering PMO (a designar)
VERSAO: 1.0.0-draft
DATA: 2026-12-02
STATUS: DRAFT / UNVERIFIED
GATES: G0 requisitos; G1 dados de fornecedor; G2 projeto; G3 ensaios; G4 FAT/SAT; G5 decisão industrial
CONSUMIDORES: MEX Energia, ParametrIX, HIX, VUC, TURBIX, AERO CONCEPTS, Broad Brasil, PIT/Nexus
-->
# MEX Energia — demonstradores industriais e DataIX Cloud

**Versão:** 1.0.0-draft · **Data:** 2026-12-02 · **Status:** DRAFT / UNVERIFIED  
**Natureza:** plano de engenharia e industrialização; não é projeto executivo nem compromisso de parceiros.

## 1. Objetivo

Desenvolver quatro entregáveis conectados:

1. Câmara climática / sistema de condicionamento de admissão para validar a UGEE1000BR em condições ambientais críticas, incluindo 45 °C e 50 °C como pontos de ensaio propostos.
2. Programa TIAC (Turbine Inlet Air Cooling) com parceiro tecnológico internacional, transferência de tecnologia e estratégia de fabricação local.
3. Chiller de absorção com Broad Brasil como parceiro-alvo para desenvolvimento, industrialização local e oferta nacional/internacional com manufatura digital / Indústria 4.0.
4. Definição de requisitos e metas DataIX Cloud com base em ASHRAE, IEEE, Uptime Institute e benchmark Green500/TOP500 para eficiência computacional.

A execução será integrada ao ParametrIX (CAD/CAE/CAM), HIX (orquestração), VUC (evidência independente) e TURBIX (engenharia de turbomáquinas).

## 2. Evidências e limites atuais

### 2.1 UGEE1000BR

A brochura fotografada pelo sponsor identifica AERO Energia / Grupo AERO CONCEPTS, modelo UGEE1000BR, turbina a etanol para geração elétrica e declara capacidade de geração de 1 MW. O site de produto informado pelo sponsor é https://www.aeroconcepts.com.br/produtos/energia/ugee1000br, mas não foi possível recuperar tecnicamente a página nesta revisão.

**Não verificado:** potência líquida contínua, consumo específico, eficiência, vazão e temperatura do escape, limites de contrapressão, envelope de admissão, emissões, disponibilidade, mapa de desempenho, requisitos de manutenção, certificações e compatibilidade com TIAC. Os dados devem vir de datasheet controlado e revisão do fabricante.

### 2.2 PIT SJC / Cluster

As fotografias fornecidas mostram instalações identificadas como PIT e Centro Empresarial IV, além de placas de empresas residentes/associadas, incluindo Dassault Systèmes. Isso documenta contexto físico e ecossistema, não contratação, licença, parceria técnica, acesso a laboratório ou capacidade reservada.

O PIT publica programas de internacionalização, Escritório de Projetos, LiNKi e Centros de Desenvolvimento Tecnológico. A adequação do MEX deve ser submetida ao PIT/Nexus com pedido formal de enquadramento, interlocutor, modalidade, custos e critérios de elegibilidade.

Fonte: https://pitsjc.org.br/programas/

## 3. Entregável E1 — Câmara climática e validação da turbina

### 3.1 Requisito de missão

Projetar e validar um sistema de ensaio ambiental capaz de controlar a condição do ar de admissão e caracterizar o desempenho da turbina sob condições ambientais críticas. Pontos de 45 °C e 50 °C são **pontos de teste propostos**, sujeitos à confirmação do fabricante e à análise de segurança.

A expressão “manter condição ISO” precisa ser transformada em requisito mensurável: identificar a norma e edição aplicáveis, a variável controlada, tolerância, ponto de medição, regime transitório, incerteza e critério de estabilidade. Não presumir que exista uma única condição ISO que represente todos os envelopes de operação.

### 3.2 Arquitetura funcional a estudar

- Câmara / plenum de admissão com isolamento térmico e distribuição uniforme.
- Unidade de aquecimento e/ou resfriamento para estabelecer o ponto de ensaio; controle de umidade quando necessário.
- Controle de pressão, vazão mássica e perda de carga dentro dos limites do fabricante.
- Instrumentação calibrada: temperatura em múltiplos pontos, umidade, pressão absoluta/diferencial, vazão, vibração, rotação, potência elétrica, combustível e emissões conforme plano.
- Aquisição de dados sincronizada, intertravamentos, detecção de incêndio, ventilação, exaustão e parada segura.
- Medição das condições ambientais e correção de desempenho segundo método acordado com o fabricante e norma aplicável.
- Interface com sistema TIAC separada da câmara de qualificação, para distinguir ensaio de equipamento, teste de subsistema e demonstração integrada.

### 3.3 Matriz mínima de ensaio proposta

| Caso | Condição de entrada | Objetivo | Evidência |
|---|---|---|---|
| E1-T01 | condição de referência do fabricante | baseline e repetibilidade | dados brutos + relatório |
| E1-T02 | ambiente quente 45 °C | estabilidade e mapa de desempenho | curva corrigida e incerteza |
| E1-T03 | ambiente quente 50 °C | limite de ensaio, apenas se aprovado pelo fabricante | autorização + dados + relatório |
| E1-T04 | variação de umidade / pressão | sensibilidade ambiental | matriz de sensibilidade |
| E1-T05 | partida, carga parcial e transientes | resposta dinâmica e proteções | séries temporais e eventos |
| E1-T06 | ensaio integrado com TIAC | ganho líquido, consumo auxiliar e impacto operacional | balanço energético |

**Gate de segurança:** não operar a turbina dentro de uma câmara improvisada ou confinada. A instalação deve ser concebida por especialistas em turbomáquinas, combustão, ventilação, incêndio, exaustão, acústica, elétrica e segurança de processo; fabricante e responsáveis técnicos devem aprovar o plano e os limites antes de qualquer teste.

### 3.4 Aceitação

- Requisitos de ensaio aprovados pelo fabricante.
- Análise de risco e HAZID/HAZOP conforme escopo.
- Calibração rastreável dos instrumentos.
- Uniformidade, estabilidade, vazão e perda de carga demonstradas.
- Incerteza de medição e método de correção documentados.
- Repetibilidade dentro dos limites definidos antes do ensaio.
- Dados brutos, configuração, firmware, combustível, ambiente e hashes preservados pelo VUC.
- Relatório revisado e assinado por responsáveis técnicos.

## 4. Entregável E2 — TIAC e parceria internacional

TIAC significa *Turbine Inlet Air Cooling*. O programa deve tratar a refrigeração da admissão como subsistema de desempenho da turbina, não como ganho gratuito.

### 4.1 Objetivo industrial

Selecionar tecnologia e parceiro internacional para transferência de know-how, codesenvolvimento, fabricação local, montagem, comissionamento, manutenção e exportação a mercados adequados.

### 4.2 Rotas técnicas a comparar

- Resfriamento evaporativo: depende de bulbo úmido, umidade e qualidade da água.
- Serpentina/chiller mecânico: demanda potência auxiliar e rejeição de calor.
- Armazenamento térmico / ice storage: desloca carga e pode reduzir pico, com CAPEX e perdas.
- Integração com chiller de absorção: depende de fonte térmica, temperaturas, COP, rejeição e perfil de operação.
- Soluções híbridas: avaliar controle, redundância, fouling, corrosão e manutenção.

### 4.3 Modelo de parceria e mercado

- Longlist e shortlist de OEMs / integradores com referências comprováveis.
- NDA, data room, matriz de propriedade intelectual e liberdade de operação.
- Acordo de codesenvolvimento/licença com território, royalties, exclusividade e suporte definidos.
- Plano de transferência de tecnologia e qualificação de fornecedores nacionais.
- Pacote de fabricação: BOM, desenhos liberados, processos especiais, inspeção, testes de aceitação e rastreabilidade.
- Estratégia de mercado por clima, combustível, potência, aplicação e regulação local.
- Piloto pago ou carta de intenção antes de CAPEX de produção.

### 4.4 Gate de aceitação

Estudo comparativo com balanço térmico e elétrico, consumo parasita, ganho líquido de potência, impacto na eficiência, água, custo nivelado, disponibilidade, manutenção, risco de corrosão e business case. Nenhuma promessa de ganho de potência será publicada sem mapa do fabricante e medição independente.

## 5. Entregável E3 — Chiller de absorção / Broad Brasil

### 5.1 Objetivo

Desenvolver com Broad Brasil como parceiro-alvo um chiller de absorção fabricável localmente, projetado digitalmente e preparado para produção repetível, assistência e exportação.

### 5.2 Engenharia necessária

- Seleção do par de trabalho e faixa de temperatura conforme aplicação (ex.: água/LiBr para água gelada; outras químicas somente após análise de segurança e aplicação).
- Balanço de massa e energia, COP térmico, consumo elétrico auxiliar e rejeição de calor.
- Caracterização da fonte térmica: vazão, temperatura, composição, contrapressão admissível e perfil horário do escape da turbina.
- Trocadores, gerador, absorvedor, condensador, evaporador, bombas, vácuo, purga, materiais e corrosão.
- Integração com TIAC e/ou DataIX sem contabilizar duas vezes a mesma energia térmica.
- Análise de operação parcial, partida, desligamento, resposta transitória, incrustação e manutenção.
- Avaliação de requisitos legais e normas aplicáveis a vasos, tubulações, máquinas, fluidos e segurança.

### 5.3 Industrialização 4.0

- CAD paramétrico, BOM e gestão de configuração no ParametrIX.
- CAE térmico, estrutural, CFD e análise de tensões conforme criticidade.
- CAM, roteiros, fixtures, rastreabilidade de lote e inspeção.
- Gêmeo digital do processo de fabricação e plano de controle.
- Instrumentação de teste, FAT, SAT, comissionamento e histórico de serviço.
- Conectividade industrial e telemetria com segurança OT/IT; operação segura não depende de cloud.

### 5.4 Aceitação

Datasheet e interfaces aprovados, protótipo fabricado, testes de capacidade/COP/estabilidade, incerteza documentada, inspeção, FAT/SAT, análise de falhas e revisão de responsável técnico. Produção local e exportação dependem de acordo comercial, qualificação, certificação e demanda demonstrada.

## 6. Entregável E4 — DataIX Cloud: requisitos, normas e benchmarks

### 6.1 Não confundir quatro coisas

- **ASHRAE:** referências térmicas e de refrigeração para ambientes de processamento de dados; selecionar edição, classe ambiental e limites conforme equipamento real.
- **IEEE:** normas de interconexão elétrica, proteção, qualidade de energia, distribuição DC e interoperabilidade; verificar status de cada projeto/edição antes de declarar conformidade.
- **Uptime Institute:** Tier I–IV são classificações de topologia e desempenho operacional da infraestrutura do data center; certificação formal é processo próprio. Tier IV é meta possível, não rótulo autodeclarado.
- **Green500/TOP500:** benchmark/ranking de eficiência de supercomputadores (performance por watt) e desempenho HPC. Não é classificação de disponibilidade nem certificação de data center.

### 6.2 Referências iniciais a avaliar

- ASHRAE Thermal Guidelines for Data Processing Environments e Liquid Cooling Guidelines; obter edição vigente e aplicar limites com base em hardware e ambiente.
- IEEE P4200: projeto ativo para requisitos de interconexão e interoperabilidade de data centers com rede elétrica; não chamar de norma publicada enquanto estiver em desenvolvimento.
- IEEE 3710 / P3710.1: avaliar aplicabilidade a data centers modulares e distribuição DC; confirmar status, escopo e edição vigentes.
- Uptime Institute Tier Standard: definir requisito de disponibilidade, manutenção concorrente e tolerância a falhas; submeter eventual certificação à própria entidade.
- TOP500/Green500: definir benchmark reproduzível e potência medida na fronteira do sistema, incluindo metodologia, workload, hardware, software e condições ambientais.

### 6.3 Métricas DataIX

**Infraestrutura:** disponibilidade, manutenibilidade, fault tolerance, falhas comuns, tempo de recuperação, capacidade elétrica, autonomia, qualidade de energia, PUE/WUE quando aplicável.

**Computação:** performance por workload, FP64/FP32/AI throughput, latência, throughput, utilização, eficiência em operações por watt, memória e rede.

**Energia e térmica:** kW IT, kW facility, energia total, PUE, temperatura de supply/return, vazão, delta-T, energia de refrigeração, calor recuperado, água e emissões.

**Economia:** CAPEX, OPEX, custo/kWh, custo por workload, utilização faturável, SLA, margem e payback.

**Regra:** Tier, PUE e Green500 medem dimensões diferentes. Não somar nem substituir um pelo outro. DataIX deverá publicar metas separadas e limites de sistema.

### 6.4 Decisão de Tier

Produzir matriz de requisitos comparando Tier III e Tier IV antes de selecionar meta. A decisão considera impacto de falha, custo de redundância, manutenção, equipe 24×7, autonomia, distribuição elétrica e refrigeração. Só declarar “Tier Certified” após avaliação formal pelo Uptime Institute.

## 7. Integração com ParametrIX / HIX / VUC / TURBIX

| Plataforma | Responsabilidade |
|---|---|
| ParametrIX | requisitos, CAD, CAE, CAM, BOM, configuração, processo e dossiê |
| HIX | orquestração de agentes, workflows, aprovações e integrações |
| VUC | proveniência, hashes, versões, assinatura, critérios e estado PASS/FAIL/UNVERIFIED |
| TURBIX | engenharia de turbina, mapas, interfaces, ensaios e riscos |
| MEX PMO | escopo, custo, cronograma, contratos, riscos e decisão de investimento |

Fluxo: requisito → modelo → simulação → revisão independente → plano de ensaio → fabricação → inspeção → FAT/SAT → correlação → liberação humana.

## 8. Backlog executável proposto

| ID | Prioridade | Entrega | Critério de aceite |
|---|---|---|---|
| MEX-019 | P0 | Requisitos e data pack UGEE1000BR | datasheet controlado e interfaces confirmadas |
| MEX-020 | P0 | Requisitos da câmara climática | URS, envelope, matriz de ensaio, HAZID e aprovação fabricante |
| MEX-021 | P1 | Projeto conceitual da câmara / admissão | balanços, CFD, perda de carga, instrumentação e segurança revisados |
| MEX-022 | P0 | Estudo de alternativas TIAC | comparação técnica/econômica com consumo parasita |
| MEX-023 | P1 | Parceria internacional TIAC | shortlist, NDA, IP, transferência e plano de mercado |
| MEX-024 | P0 | Data pack Broad / chiller | mapas, interfaces térmicas e dados operacionais |
| MEX-025 | P1 | Chiller absorção CAD/CAE/CAM | protótipo, testes e revisão técnica |
| MEX-026 | P1 | Industrialização 4.0 do chiller | processo, BOM, controle, rastreabilidade e FAT |
| MEX-027 | P0 | DataIX standards & Tier requirements | matriz ASHRAE/IEEE/Uptime e decisão de Tier |
| MEX-028 | P1 | Green500/TOP500 benchmark protocol | workload, medição, fronteira e relatório reproduzível |
| MEX-029 | P1 | Integração TIAC + chiller + turbina | balanço integrado sem dupla contagem térmica |
| MEX-030 | P1 | DataIX pilot energy/thermal demonstrator | telemetria, FAT/SAT e métricas medidas |

Itens acima são backlog proposto; não são PRs individuais abertos nem entregas concluídas.

## 9. Governança, gates e evidência

- G0: requisitos, fronteiras de sistema, responsáveis e normas aplicáveis aprovados.
- G1: data packs e interfaces de fornecedores confirmados.
- G2: projeto conceitual, análises de risco e revisão independente.
- G3: protótipo, plano de inspeção, calibração e ensaios aprovados.
- G4: FAT/SAT e correlação com critérios pré-definidos.
- G5: industrialização, cadeia de suprimentos, certificações e mercado.
- G6: decisão de investimento Go/Hold/No-Go.

Estados VUC: PASS, FAIL, UNVERIFIED, WAIVED. Sem evidência não existe PASS. IA não aprova sozinha segurança, projeto, fabricação ou operação.

## 10. Decisões e informações pendentes

1. Confirmar com AERO CONCEPTS o envelope de admissão, mapa de desempenho, exaustão e autorização de ensaio a 45/50 °C.
2. Definir a norma/condição ISO específica pretendida e os critérios de correção.
3. Definir se a câmara é para componente, admissão, conjunto turbina ou ensaio integrado; o escopo altera radicalmente CAPEX e segurança.
4. Obter dados de TIAC e parceiros internacionais.
5. Obter dados e disponibilidade de engenharia da Broad Brasil.
6. Confirmar no PIT/Nexus programa, cluster, laboratório, agenda, custos, IP e modalidade de contratação.
7. Definir carga DataIX, perfil de workload, autonomia, disponibilidade e orçamento.
8. Selecionar meta Tier após análise comparativa, sem declarar certificação antecipada.
9. Definir benchmark Green500/TOP500 compatível com o workload e o hardware escolhido.

**Conclusão:** programa tecnicamente estruturado para diligência e engenharia conceitual. Todos os resultados de desempenho, parceria, acesso, fabricação e certificação permanecem UNVERIFIED até evidência formal.
