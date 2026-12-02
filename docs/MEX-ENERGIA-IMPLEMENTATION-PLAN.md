# MEX ENERGIA — da ideia à implementação

> **GOS3**
> - Responsável: MEX Energia — governança do programa (owner a designar)
> - Artefato: `docs/MEX-ENERGIA-IMPLEMENTATION-PLAN.md`
> - Versão: 0.4.0-draft
> - Data: 2026-12-02
> - Status: DRAFT — planejamento integrado; engenharia e viabilidade ainda não aprovadas
> - Consumidores: PIT SJC/Nexus, AERO CONCEPTS, Broad Brasil, integradores de Data Center, parceiros de P&D e financiadores
> - Dependências: datasheets de fornecedores, levantamentos de site, contratos de acesso a laboratórios, medições de carga e consultas de utilidades
> - Gates: G0 requisitos; G1 arquitetura; G2 engenharia; G3 protótipo; G4 testes; G5 aprovação humana; G6 decisão de investimento
> - Evidência: nenhuma aprovação técnica/comercial é inferida deste documento
>
> **Regra de governança:** PASS / FAIL / UNVERIFIED. Toda afirmação de disponibilidade, desempenho, custo, segurança ou certificação deve apontar fonte, data, responsável e método.

## 1. Objetivo e produto

Desenvolver a **MEX Energia** como plataforma integrada de energia, frio, computação e engenharia assistida por IA. O primeiro produto comercial é o **DataIX Cloud — Tier X (designação interna MEX)**, um conceito modular de Data Center/HPC/IA. “Tier X” não é classificação Uptime Institute nem certificação. Requisitos de disponibilidade serão especificados por arquitetura e ensaios, com Tier III/IV como referências externas quando aplicável.

A evolução futura é o **Data Cloud Mobile Óptico**: arquitetura de computação móvel, heterogênea e fotônica/óptica, com pesquisa de computação quântica fotônica. É uma linha de P&D de longo prazo, não premissa de receita do MVP.

### Dois horizontes de negócio
- **MEX Compute (0–5 anos):** capacidade GPU/HPC, IA, CAD/CAE/CAM, colocation modular, refrigeração, energia gerenciada e armazenamento.
- **MEX Frontier (5–100 anos):** fotônica integrada, interconexões ópticas, computação óptica, sistemas móveis de alto desempenho e pesquisa quântica.

## 2. Princípios de arquitetura

1. **IA-first, human-accountable:** IA automatiza geração, iteração, análise e verificação de artefatos. Responsável técnico habilitado aprova projeto, segurança, fabricação, comissionamento e operação.
2. **VUC independente:** verifica proveniência, hashes, versões, evidências, assinaturas e critérios; não certifica fisicamente equipamentos nem substitui ensaios.
3. **HIX:** orquestra agentes, sessões, ferramentas e workflows; não aprova a própria saída nem emite prova VUC.
4. **ParametrIX:** ambiente de engenharia CAD/CAE/CAM, biblioteca e integração MCP/API.
5. **OIX:** interoperabilidade de instrumentação óptica; não confundir com computação óptica.
6. **TURBIX:** aplicação/linha de engenharia de turbomáquinas; integração por contrato/API, mantendo ciclo de vida próprio.
7. **DataIX Cloud:** infraestrutura computacional, energia, refrigeração, armazenamento, rede e operação.
8. **Sem dupla contagem térmica ou elétrica:** todo balanço deve explicitar fronteiras, perdas, auxiliares e energia líquida.
9. **Sem certificação presumida:** “Tier X”, OCP, normas elétricas e certificações somente após avaliação formal e evidência.

## 3. Programa de execução — fases e entregáveis

### Fase 0 — Projeto executivo digital do DataIX Cloud e Data Cloud Mobile Óptico

**Objetivo:** fechar requisitos e arquitetura antes de comprar equipamentos.

Entregáveis:
- E0.1 — Product Requirements Document (PRD), casos de uso, perfis de carga e SLOs.
- E0.2 — arquitetura física e lógica do DataIX: containers, salas técnicas, energia, refrigeração, rede, segurança e operação.
- E0.3 — arquitetura elétrica: AC/DC, estudo de barramento 800 VDC, conversores, proteção, aterramento, seletividade, arco DC, UPS e BESS.
- E0.4 — arquitetura térmica: liquid cooling, rejeição de calor, recuperação térmica, chiller e TIAC.
- E0.5 — arquitetura computacional: GPU/HPC, CPU, storage, fabric, scheduler, observabilidade e multi-tenancy.
- E0.6 — modelo BIM/CAD 3D, diagramas unifilares, P&IDs, layout, listas de materiais e interfaces.
- E0.7 — estudos CAE: CFD térmico, distribuição de ar/líquido, análise estrutural, vibração, cargas e cenários de falha.
- E0.8 — CAM/DFM/DFA: modularização, fabricação, montagem, inspeção e plano de testes.
- E0.9 — FMEA/FMECA, HAZID/HAZOP conforme escopo, matriz de riscos e requisitos de segurança.
- E0.10 — arquitetura Frontier: roadmap de fotônica, óptica, computação quântica e mobile; TRL inicial e métricas comparáveis.
- E0.11 — CAPEX/OPEX, TCO, cenários de receita, sensibilidade, fluxo de caixa e riscos.
- E0.12 — plano de implantação SJC/Mauá e matriz make/buy/partner.

**Gate G0:** requisitos, premissas, limites de sistema, critérios de aceitação e owners aprovados. Sem G0, não congelar design.

### Fase 1 — Viabilizar VUC, ParametrIX, HIX, OIX e TURBIX

**Objetivo:** transformar o ecossistema de software em uma cadeia de engenharia verificável.

Entregáveis:
- E1.1 — inventário de repositórios, versões, licenças, APIs, dependências e responsáveis.
- E1.2 — contratos versionados entre HIX, VUC, ParametrIX, OIX e TURBIX.
- E1.3 — adaptadores API/MCP, autenticação, autorização, auditoria e gestão de segredos.
- E1.4 — workflow de engenharia: requisito → CAD → CAE → CAM → revisão → evidência → aprovação.
- E1.5 — esquema de evidência VUC: origem, timestamp, hash, ferramenta, versão, parâmetros, resultado e assinatura.
- E1.6 — catálogo de skills e agentes com permissões mínimas, sandbox e limites de execução.
- E1.7 — testes de contrato, integração, regressão, segurança, resiliência e recuperação.
- E1.8 — benchmark inicial de acurácia por domínio; métricas de erro, incerteza, convergência e reprodutibilidade.
- E1.9 — relatório de lacunas e plano de adequação para cobertura de testes de software.

**Gate G1:** integração demonstrada em ambiente controlado; VUC independente; nenhum agente com permissão para autoaprovação ou bypass de safety gate.

### Fase 2 — Turbina a etanol: engenharia CAD/CAE/CAM com AERO CONCEPTS

**Objetivo:** produzir pacote digital de engenharia para avaliação conjunta do equipamento de referência UGEE1000BR e seus limites de adaptação a etanol.

Entregáveis:
- E2.1 — pacote de entrada controlado: datasheet, desenhos, materiais, combustível, mapas de operação, limites, emissões e interfaces fornecidos pelo fabricante.
- E2.2 — modelo CAD 3D/2D e árvore de configuração conforme dados autorizados.
- E2.3 — balanço de massa e energia, PCI real do combustível, vazões, potência líquida e auxiliares.
- E2.4 — CAE térmico, CFD de combustão/escoamento quando dados e modelos permitirem, análise estrutural e térmica.
- E2.5 — avaliação de combustor, injetores, controle, materiais, partida, transientes, emissões e compatibilidade do etanol.
- E2.6 — CAM/DFM para componentes autorizados e plano de inspeção dimensional.
- E2.7 — FMEA/HAZOP, matriz de riscos e plano de ensaios.
- E2.8 — relatório de discrepâncias e perguntas formais ao fabricante.
- E2.9 — pacote de revisão assinado pelo responsável técnico e aceite do fabricante.

**Restrições:** não assumir dual-fuel, potência nominal líquida, consumo, eficiência, emissões ou garantia sem confirmação documental do fabricante. IA não autoriza alteração de combustor, injetores, controle ou sistema de combustível.

**Gate G2:** revisão formal AERO CONCEPTS e responsável técnico; ensaios e homologações necessários identificados antes de qualquer fabricação/operação.

### Fase 3 — Chiller de absorção: engenharia CAD/CAE/CAM com Broad Brasil

**Objetivo:** especificar recuperação térmica e produção de água gelada com chiller de absorção.

Entregáveis:
- E3.1 — datasheet e curva de desempenho do chiller candidato.
- E3.2 — balanço térmico com vazão mássica, temperatura, composição e contrapressão da exaustão.
- E3.3 — comparação LiBr/água e NH3/água conforme faixa de temperatura e aplicação.
- E3.4 — PFD/P&ID, modelo CAD, layout, tubulações, bombas, torre/circuito de rejeição e instrumentação.
- E3.5 — CAE térmico/hidráulico, pinch analysis, perdas de carga e cenários parciais.
- E3.6 — análise de corrosão, cristalização, vácuo, qualidade da água e manutenção conforme tecnologia.
- E3.7 — CAM/DFM para skids, suportes, tubulações e componentes fabricáveis.
- E3.8 — plano de FAT/SAT, comissionamento e medição de COP e capacidade real.
- E3.9 — relatório de integração com TIAC e liquid cooling, sem dupla contagem da energia térmica.

**Gate G3:** revisão Broad Brasil, balanço de energia aprovado e plano de ensaio acordado.

### Fase 4 — Cluster IA, servidores e liquid cooling

**Objetivo:** especificar e montar o demonstrador computacional modular.

Entregáveis:
- E4.1 — dimensionamento de cluster por workload, GPU/CPU, memória, storage e rede.
- E4.2 — rack design, barramento e distribuição, conversores e proteções.
- E4.3 — seleção de liquid cooling (direct-to-chip/rear-door/loop) por densidade térmica e fornecedor.
- E4.4 — CDU, manifolds, bombas, sensores, fluido, vazão, pressão, detecção de vazamento e contenção.
- E4.5 — integração BESS/UPS/EMS e plano de failover.
- E4.6 — automação de provisionamento, scheduler, observabilidade, billing e isolamento de tenants.
- E4.7 — FAT de racks, burn-in, stress, teste térmico e validação de consumo.
- E4.8 — SAT no local, teste de carga, recuperação, disponibilidade e segurança.
- E4.9 — baseline de PUE/WUE e energia por workload, medidos em operação; não estimados como resultado final.

**Gate G4:** FAT/SAT aprovados, proteção e segurança revisadas, capacidade e consumo medidos.

### Fase 5 — Cluster no PIT, mapa de implantação e Business Plan MEX

**Objetivo:** estabelecer parceria e piloto no ecossistema PIT SJC, com alternativa de implantação industrial em SJC/Mauá.

Entregáveis:
- E5.1 — proposta técnica ao PIT com pedido de reunião, escopo, confidencialidade e modalidade de acesso aos laboratórios.
- E5.2 — matriz de aderência LSC/CDM/EMI-EMC/LEL a cada pacote de trabalho.
- E5.3 — plano de uso de infraestrutura: agenda, custos, responsáveis, acesso remoto, dados, propriedade intelectual e segurança.
- E5.4 — mapa de parceiros: PIT/Nexus, IPT, ICTs, AERO CONCEPTS, Broad Brasil, integradores, fornecedores e clientes.
- E5.5 — shortlist de terrenos/site em SJC e Mauá, com consultas formais de gás, energia, água, fibra, zoneamento e licenciamento.
- E5.6 — plano comercial: GPU-hours, HPC, colocation, CAD/CAE/CAM, refrigeração, energia e serviços gerenciados.
- E5.7 — cartas de interesse, pilotos pagos ou contratos condicionais de capacidade.
- E5.8 — Business Plan 5 anos, CAPEX/OPEX, TCO, fluxo de caixa, DSCR, cenários e sensibilidade.
- E5.9 — plano de financiamento separado: P&D, infraestrutura, equipamentos e capital de giro.
- E5.10 — plano de governança, riscos, equipe, contratação, operação e expansão.
- E5.11 — roadmap Data Cloud Mobile Óptico com TRLs, parceiros acadêmicos, marcos de pesquisa e fontes de fomento.
- E5.12 — Investment Decision Pack com decisão Go / Hold / No-Go.

**Gate G5:** acesso ao PIT e condições comerciais confirmados; cliente-âncora e site com utilidades verificados; modelo financeiro aprovado.

## 4. PIT SJC — hipótese de colaboração

A página pública de laboratórios do PIT descreve:
- **LSC — Simulação e Sistemas Críticos:** cluster informado de 160 cores/512 GB RAM; Ansys, CATIA e PolyWorks; serviços CFD/FEA, escaneamento, desenho 2D/3D e impressão 3D.
- **CDM — Centro de Desenvolvimento em Manufatura:** usinagem de 3, 4 e 5 eixos, eletroerosão, fresamento, torneamento e medição por coordenadas.
- **EMI/EMC:** câmara semianecóica e ensaios de compatibilidade/interferência eletromagnética.
- **LEL/IPT:** materiais avançados, compósitos, processos de fabricação e caracterização.

A página informa contratação de cessão de infraestrutura ou prestação de serviços, com profissionais especializados. A disponibilidade, valores, agenda, licenças, capacidade atual e condições de acesso devem ser confirmadas diretamente com o PIT e gestores dos laboratórios.

**Contato público informado pelo PIT:** laboratorios@pitsjc.org.br.  
**Endereço:** Av. Dr. Altino Bondesan, 500, Distrito de Eugênio de Melo, São José dos Campos/SP.

### Enquadramento Nexus
Solicitar ao Nexus diagnóstico para programa adequado (Lab, Growth, Growth Digital/Tech ou PD&I conforme modalidade vigente). Os ZIPs recebidos correspondem ao Batch 25 / Edital 025/2025 e resultados de 2025; são referência histórica, não edital vigente. Confirmar chamada, datas, requisitos e programa atuais antes da inscrição.

## 5. Arquitetura técnica de alto nível

```text
MEX ENERGY / EMS ── Turbina ── Rede / AC bus
       │                │
       │                └── Recuperação térmica ── Absorption chiller
       │                                             │
       ├── BESS / PCS ── 800 VDC bus ── DC/DC ── GPU racks
       │                                             │
       └── Supervisão / medição ── Liquid cooling ───┘

HIX ── agentes e workflows
 │
 ├── ParametrIX ── CAD / CAE / CAM
 ├── TURBIX ── engenharia de turbomáquinas
 ├── OIX ── instrumentação óptica
 └── VUC ── proveniência / integridade / evidências / verificação

DataIX Cloud ── HPC / GPU / storage / network / tenants / billing

MEX Frontier ── fotônica / óptica / quântica / mobile computing
```

O barramento 800 VDC é uma hipótese de projeto a avaliar com fornecedores e referências técnicas abertas (incluindo OCP); não declarar conformidade OCP antes de verificar especificação, implementação e ensaios.

## 6. Modelo de receita

- Capacidade GPU sob reserva e sob demanda.
- GPU-hours e inferência.
- HPC para CFD/FEA/CAE.
- Licenciamento/serviços de workflow CAD/CAE/CAM quando permitido.
- Colocation e infraestrutura gerenciada.
- Serviços de energia, frio e gestão térmica quando houver contrato e autorização.
- P&D contratado e projetos cooperados.

Não presumir cliente, receita, ocupação, tarifa, economia ou retorno. A viabilidade exige LOIs/contratos, perfil horário de carga, custos de combustível, tarifas, conexão, água, conectividade, CAPEX e OPEX.

## 7. Métricas e aceitação

- Engenharia: requisitos rastreados, revisão independente, discrepâncias fechadas.
- CAE: convergência, verificação de malha, validação contra referência e incerteza.
- IA: benchmark por tarefa, taxa de erro, alucinação detectada, reprodutibilidade.
- VUC: evidências íntegrias, hashes verificados, assinatura validada, cadeia de custódia.
- Infraestrutura: potência líquida, disponibilidade, PUE/WUE medidos, eficiência por workload.
- BESS: round-trip efficiency, ciclos, SOC, disponibilidade e energia de backup.
- Segurança: testes de proteção, failover, alarmes, interlocks e recuperação.
- Comercial: contratos, receita recorrente, utilização, margem e churn.

100% de cobertura de testes de software pode ser uma meta para escopo de código próprio, mas não comprova acurácia física, segurança de máquina ou certificação.

## 8. Riscos e controles

- Combustível/garantia da turbina: confirmação formal do fabricante.
- Exaustão/absorção: balanço térmico e limites de contrapressão.
- 800 VDC: análise de arco, isolamento, seletividade e procedimentos.
- Liquid cooling: vazamento, corrosão, qualidade do fluido e redundância.
- Energia/gás: consulta formal de concessionária e estudo de conexão.
- Data Center: demanda contratada, fibra, água, licenças e segurança.
- IA em engenharia: revisão humana, trilha de auditoria e limites de autonomia.
- Propriedade intelectual: NDA, background/foreground IP e licenças.
- Fomento: elegibilidade, contrapartida, TRL, cronograma e despesas permitidas.

## 9. Decisões ainda abertas

1. Site-piloto: PIT SJC, site próprio em SJC ou Mauá.
2. Combustível e autorização de configuração da turbina.
3. Potência líquida e perfil de carga do DataIX.
4. Arquitetura 800 VDC e fornecedores.
5. Capacidade BESS em MW/MWh e duração de backup.
6. Tecnologia e capacidade do chiller de absorção.
7. GPU/CPU, densidade de rack e sistema liquid cooling.
8. Cliente-âncora e contrato mínimo.
9. Programa Nexus vigente e rota de fomento.
10. Responsáveis técnicos e parceiros executores.

## 10. Definition of Done do programa

O programa só poderá ser declarado pronto para investimento quando:
- Todos os pacotes de engenharia tiverem requisitos, responsáveis e revisões.
- Dados de fornecedores e sites estiverem documentados.
- Simulações tiverem verificação e validação adequadas ao uso.
- Ensaios e aprovações de segurança estiverem planejados e executados conforme etapa.
- VUC verificar a cadeia de evidências.
- Clientes e receita estiverem documentados.
- CAPEX/OPEX e cenários financeiros forem revisados.
- Riscos residuais forem aceitos por responsáveis autorizados.
- O comitê humano emitir decisão formal Go / Hold / No-Go.

**Status final deste documento: DRAFT / UNVERIFIED. Não é projeto executivo liberado para construção, fabricação, conexão ou operação.**


---

## 10. Dossiê executivo, governança e controle documental

Esta especificação técnica é subordinada ao índice executivo `docs/README.md`. A estrutura documental adota práticas de apresentação e governança comuns em consultoria de gestão (estilo executivo), sem representar documento produzido, aprovado ou endossado pela PwC.

Documentos controlados:
- `docs/00-EXECUTIVE-CHARTER.md` — mandato, escopo, resultados e gates.
- `docs/01-BUSINESS-CASE.md` — tese estratégica, mercado, alternativas e disciplina de capital.
- `docs/02-GOVERNANCE-OPERATING-MODEL.md` — fóruns, RACI, direitos de decisão e change control.
- `docs/03-DELIVERY-ASSURANCE.md` — workstreams, sprints, DoR/DoD, QA e stage gates.
- `docs/04-RISK-REGISTER.md` — riscos, controles, responsáveis e escalonamento.
- `docs/05-PIT-DUE-DILIGENCE.md` — aderência dos laboratórios, perguntas e diligência Nexus.
- `docs/06-COMMERCIAL-FINANCIAL-MODEL.md` — estrutura de receita, CAPEX/OPEX e sensibilidades.
- `docs/07-REQUIREMENTS-ACCEPTANCE.md` — rastreabilidade e evidência de aceitação.
- `docs/08-ASSUMPTIONS-DEPENDENCIES.md` — fatos, hipóteses, desconhecidos e dependências.
- `docs/09-DELIVERABLE-REGISTER.md` — registro mestre dos entregáveis.
- `docs/10-DECISION-AND-CHANGE-LOG.md` — decisões e mudanças propostas.

### 10.1 Regras de status

- `PASS`: critério verificado por evidência identificável e revisada.
- `FAIL`: critério não atendido por evidência.
- `UNVERIFIED`: evidência ausente, insuficiente ou não revisada.
- `WAIVED`: exceção aprovada por autoridade nomeada, com justificativa e validade.
- `PLANNED` não significa iniciado; `IN_PROGRESS` não significa aceito; PR planejado não é PR aberto.

### 10.2 Correção de planejamento

O registro contém sete ciclos nomeados S0 a S6 (sete sprints/work packages de programa), e não seis. Os 18 itens MEX-001 a MEX-018 permanecem planejados; apenas PRs efetivamente encontrados no GitHub podem ser reportados como abertos ou concluídos. O PR #1 é o PR guarda-chuva desta documentação e não substitui os PRs executáveis de implementação.

### 10.3 Critério de liberação

Nenhuma compra de escala, fabricação, energização, alteração de sistema de combustível, operação industrial ou declaração de conformidade será autorizada apenas com base nesta documentação. Aplicam-se os gates, revisões independentes, evidências de ensaio e aprovações humanas definidas no charter e no modelo de governança.
