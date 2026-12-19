"""Shared helpers for the Business Central series (V5.148 draft): slugs, sources and numbered citations,
series box and navigation, tables, figures, callouts, calculator markup, SVG helpers, swim lanes and box diagrams.

Sources: content/articles/bc/p1.py ... p4.py (one per part; Parts 5-8 planned).
Build:   python3 content/articles/bc_articles.py
Styles reuse assets/css/econ.css (class "ec"); calculators reuse assets/js/econ.js.
"""
import html, re

SER_NAME = "Business Central series"
OF = 8
SLUGS = {1: "is-business-central-the-right-erp-for-your-sme", 2: "business-central-automation-stack-explained",
         3: "copilot-in-business-central-what-saves-time", 4: "business-central-agents-sales-order-and-payables",
         5: "power-automate-business-central-five-flows", 6: "business-central-mcp-server-ai-agents",
         7: "business-central-integration-patterns", 8: "business-central-ai-governance-cost-roi"}
LIVE = {1, 2, 3, 4, 5, 6, 7, 8}
PARTS = [(1, "Is Business Central the right ERP for your SME?"), (2, "The automation stack, layer by layer"),
         (3, "Copilot in daily work: what saves time"), (4, "Agents that take orders and pay bills"),
         (5, "Power Automate: five flows every SME should build"), (6, "Connecting your own AI agents through MCP"),
         (7, "Integration patterns: Shopify, WMS, CRM, EDI, banking, Power BI"), (8, "Governance, cost and ROI")]
SERIES = dict(PARTS)

ML = "https://learn.microsoft.com/en-us/dynamics365/"
SOURCES = {
    "ms_price": ("Microsoft: Dynamics 365 Business Central pricing (US list prices, paid yearly; checked December 2026)",
                 "https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing"),
    "ms_price_ca": ("Microsoft Canada: Dynamics 365 Business Central pricing (CAD list prices, paid yearly)",
                    "https://www.microsoft.com/en-ca/dynamics-365/products/business-central/pricing"),
    "ms_price_blog": ("Microsoft Dynamics 365 blog: Business Central price update and larger storage entitlement (2025)",
                      "https://www.microsoft.com/en-us/dynamics-365/blog/?p=193895"),
    "ms_lic": ("Microsoft licensing guidance: Dynamics 365 Business Central",
               "https://www.microsoft.com/licensing/guidance/Dynamics-365-Business-Central"),
    "erpr_cost": ("ERP Research: Business Central pricing 2026, complete cost breakdown (updated July 2026)",
                  "https://www.erpresearch.com/en-us/business-central-pricing-costs"),
    "mdw_isv": ("MSDynamicsWorld: Business Central vs NetSuite, 2026 total cost of ownership comparison",
                "https://msdynamicsworld.com/node/39261"),
    "qbo_ca": ("Intuit QuickBooks Canada: QuickBooks Online pricing change (new CAD list prices from March and April 2027)",
               "https://quickbooks.intuit.com/ca/resources/accountants/quickbooks-pricing-change/"),
    "odoo": ("Odoo: pricing (US, Standard and Custom plans)", "https://www.odoo.com/pricing"),
    "erpr_odoo": ("ERP Research: Odoo pricing (July 2026)", "https://www.erpresearch.com/pricing/odoo"),
    "alpha": ("AlphaVima: Best ERP for small business (notes which vendors publish list prices)",
              "https://alphavima.com/blog/best-erp-for-small-business/"),
    "plan_w1": ("Microsoft Learn: Plan and prepare for Business Central in 2026 release wave 1",
                ML + "release-plan/2026wave1/smb/dynamics365-business-central/"),
    "data_move": ("Microsoft Learn: Copilot data movement across geographies (Business Central, updated November 2026)",
                  ML + "business-central/ai-copilot-data-movement"),
    "sov": ("Microsoft Learn: Sovereign controls for Dynamics 365 Business Central (data residency)",
            "https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/public/sovereign-controls-d365-business-central"),
    "azure_ca": ("Microsoft Learn: Canada Protected B (Azure Canada Central in Toronto and Canada East in Québec City)",
                 "https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-canada-protected-b"),
    "bc29": ("ERP Software Blog: Business Central BC29 features (October 2026)",
             "https://erpsoftwareblog.com/2026/10/business-central-bc29-features/"),
    "wf": ("Microsoft Learn: Workflows in Business Central", ML + "business-central/across-workflow"),
    "wf_use": ("Microsoft Learn: Use approval workflows", ML + "business-central/across-use-workflows"),
    "wf_notif": ("Microsoft Learn: Set up workflow notifications (sent through the job queue)",
                 "https://learn.microsoft.com/en-ca/dynamics365/business-central/across-setting-up-workflow-notifications"),
    "pp_int": ("Microsoft Learn: Integrating Business Central with Microsoft Power Platform",
               ML + "business-central/dev-itpro/powerplatform/powerplatform-integration-overview"),
    "pa_lic": ("Microsoft Learn: Power Automate licensing FAQ (flows in the context of Dynamics 365 apps)",
               "https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/faqs"),
    "mcp_over": ("Microsoft Learn: Business Central MCP server overview", ML + "business-central/dev-itpro/ai/mcp-overview"),
    "mcp_cfg": ("Microsoft Learn: Configure the Business Central MCP server", ML + "business-central/dev-itpro/ai/configure-mcp-server"),
    "mcp_enh": ("Microsoft Learn: Create agentic experiences with the enhanced MCP server (2026 release wave 1)",
                ML + "release-plan/2026wave1/smb/dynamics365-business-central/create-agentic-experiences-enhanced-mcp-server"),
    "cs_agent": ("Microsoft Learn: Create agents in Copilot Studio that work with Business Central",
                 ML + "business-central/dev-itpro/ai/create-agent-in-copilot-studio"),
    "agent_design": ("Microsoft Learn: Envision and design AI agents in Business Central (agent designer)",
                     ML + "release-plan/2025wave2/smb/dynamics365-business-central/envision-prototype-custom-ai-agents-using-agent-designer"),
    "ai_in_bc": ("Microsoft Learn: AI in Business Central (Copilot features and agents)", ML + "business-central/ai-in-bc"),
    "chat": ("Microsoft Learn: Microsoft Copilot in Business Central (replaces Chat with Copilot from version 29)",
             ML + "business-central/chat-with-copilot"),
    "m365_incountry": ("Microsoft 365 blog: In-country data processing for Microsoft 365 Copilot (4 November 2025; editor's note April 2026 moves Canada to 2027)",
                       "https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/"),
    "law25": ("LégisQuébec: Act respecting the protection of personal information in the private sector (P-39.1), section 17",
              "https://www.legisquebec.gouv.qc.ca/en/document/cs/p-39.1"),
    "rm_designer": ("Microsoft 365 roadmap RM578068: Envision and design AI agents in Business Central (public preview; GA planned April 2027; updated 9 December 2026)",
                    "https://mc.merill.net/message/RM578068"),
    "bank_doc": ("Microsoft Learn: Reconcile bank accounts (automatic matching and bank reconciliation assist)",
                 ML + "business-central/bank-how-reconcile-bank-accounts-separately"),
    "cs_lic": ("Microsoft licensing guidance: Microsoft Copilot Studio (Copilot Credit prices)",
               "https://www.microsoft.com/licensing/guidance/Microsoft-Copilot-Studio"),
    "cc_packs": ("Microsoft Learn: Copilot capacity packs (notification when nearing capacity)",
                 "https://learn.microsoft.com/en-us/microsoft-365/copilot/pay-as-you-go/copilot-capacity-packs"),
    "soa_ga": ("Microsoft Learn release plan: Automate sales order taking with the Sales Order Agent (generally available 10 November 2025)",
               ML + "release-plan/2024wave2/smb/dynamics365-business-central/use-copilot-agent-capabilities-automate-sales-order-taking-process"),
    "soa_page": ("Microsoft Learn: Sales Order Agent overview (people review and approve outgoing messages)",
                 ML + "business-central/sales-order-agent"),
    "pa_plan": ("Microsoft Learn release plan: Automate payables processes with the Payables Agent (generally available 7 November 2025)",
                ML + "release-plan/2025wave2/smb/dynamics365-business-central/automate-payables-processes-payables-agent"),
    "bank_copilot": ("Microsoft Learn: Reconcile bank accounts with Copilot (bank account reconciliation assist)",
                     ML + "business-central/bank-reconciliation-with-copilot"),
    "analysis_doc": ("Microsoft Learn: Analyze data in lists with Copilot (analysis assist)", ML + "business-central/analysis-assist"),
    "sls_doc": ("Microsoft Learn: Suggest lines on sales documents with Copilot", ML + "business-central/sales-suggest-sales-lines-with-copilot"),
    "sls_faq": ("Microsoft Learn: FAQ for sales line suggestions with Copilot (production-ready preview)",
                ML + "business-central/faq-sales-suggest-sales-lines-with-copilot"),
    "mkt_text": ("Microsoft Learn: Add marketing text to items with Copilot", ML + "business-central/item-marketing-text"),
    "mkt_train": ("Microsoft Learn training: Use Copilot to create AI-powered marketing texts (tone and format options)",
                  "https://learn.microsoft.com/en-us/training/modules/trade-master-data-dynamics-365-business-central/use-copilot-create-ai-powered-marketing-texts"),
    "mkt_faq": ("Microsoft Learn: FAQ for marketing text suggestions with Copilot", ML + "business-central/faqs-marketing-text"),
    "edoc_map": ("Microsoft Learn: Map e-documents to purchase order lines with Copilot (preview)", ML + "business-central/map-edocuments-with-copilot"),
    "edoc_faq": ("Microsoft Learn: FAQ for mapping e-documents with purchase orders using Copilot (capability deprecated, replaced by the Payables Agent)", ML + "business-central/faqs-map-edocuments"),
    "shop_sync": ("Microsoft Learn: Synchronize items and inventory (Shopify connector)", ML + "business-central/shopify/synchronize-items"),
    "summarize": ("Microsoft Learn: Summarize records with Copilot (preview)", ML + "business-central/summarize-with-copilot"),
    "summ_faq": ("Microsoft Learn: FAQ for Copilot's summarize feature (production-ready preview)", ML + "business-central/faqs-summarize"),
    "autofill_faq": ("Microsoft Learn: FAQ for Copilot autofill (production-ready preview)", ML + "business-central/faqs-autofill"),
    "item_subst": ("Microsoft Learn: Suggest item substitutions with Copilot (production-ready preview)",
                   ML + "business-central/suggest-item-substitutions-copilot"),
    "prod_planning": ("Microsoft Learn: Planning (production and supply planning in Business Central)", ML + "business-central/production-planning"),
    "mrp": ("Microsoft Learn: Run full planning, MPS or MRP", ML + "business-central/production-how-to-run-mps-and-mrp"),
    "plan_concepts": ("Microsoft Learn: Design details, central concepts of the planning system",
                      ML + "business-central/design-details-central-concepts-of-the-planning-system"),
    "mfg": ("Microsoft Learn: Manufacturing (features available with the Premium experience)", ML + "business-central/production-manage-manufacturing"),
    "wh": ("Microsoft Learn: Warehouse management overview", ML + "business-central/warehouse-manage-warehouse"),
    "ceridian": ("Microsoft Learn: The Ceridian payroll extension (Ceridian HR/Payroll US and Ceridian PowerPay Canada)", ML + "business-central/ui-extensions-ceridian-payroll"),
    "pay_import": ("Microsoft Learn: Import payroll transactions", ML + "business-central/finance-how-import-payroll-transactions"),
    "costing": ("Microsoft Learn: Design details, change the costing method for items", ML + "business-central/design-details-changing-costing-methods"),
    "ca_local": ("Microsoft Learn: Local functionality in the Canadian version of Business Central",
                 ML + "business-central/localfunctionality/canada/canada-local-functionality"),
    "payroll": ("Octura Solutions: Does Business Central have payroll? (summarizes Microsoft Learn payroll import documentation)",
                "https://octurasolutions.com/erp-faq/does-business-central-have-payroll"),
    "qbo_mig": ("Microsoft Learn: The QuickBooks Online Data Migration extension", ML + "business-central/ui-extensions-quickbooks-online-data-migration"),
    "qbd_mig": ("Microsoft Learn: The QuickBooks Data Migration extension (QuickBooks Desktop)", ML + "business-central/ui-extensions-quickbooks-data-migration"),
    "sr_mfg": ("Stoneridge Software: New features in Dynamics 365 ERP solutions for manufacturers",
               "https://stoneridgesoftware.com/new-and-exciting-features-in-dynamics-365-erp-solutions-for-manufacturers/"),
    "jq_cost": ("Microsoft Learn: Schedule jobs to adjust and reconcile inventory cost", ML + "business-central/finance-adjust-reconcile-inventory-cost-job-queue"),
    "track_cost": ("Microsoft Learn: Track item cost adjustments", ML + "business-central/finance-track-inventory-costs"),
    "wf_create": ("Microsoft Learn: Create workflows to connect tasks in business processes", ML + "business-central/across-how-to-create-workflows"),
    "pa_over2": ("Microsoft Learn: Power Automate integration overview (Business Central)", ML + "business-central/dev-itpro/powerplatform/power-automate-overview"),
    "pa_auto": ("Microsoft Learn: Create automated flows (Business Central)", ML + "business-central/dev-itpro/powerplatform/automate-workflows"),
    "connector": ("Microsoft Learn: Dynamics 365 Business Central connector reference (Power Platform)", "https://learn.microsoft.com/en-us/connectors/dynamicssmbsaas/"),
    "pa_flow_types": ("Microsoft Learn: Use Business Central in Power Automate flows (flow types)", ML + "business-central/across-how-use-financials-data-source-flow"),
    "supervise": ("Microsoft Learn: Supervise agent activities (Tasks pane, review and confirm)", ML + "business-central/supervise-agent-tasks"),
    "task_pane": ("Microsoft 365 roadmap RM573363: Manage tasks from all agents in a dedicated task pane", "https://mc.merill.net/message/RM573363"),
    "soa_faq": ("Microsoft Learn: FAQ for the Sales Order Agent (inputs, attachments, limits)", ML + "business-central/faqs-sales-order-taker-agent"),
    "m365_sec": ("Microsoft Learn: Microsoft 365 Copilot AI security (prompt injection and human-in-the-loop)",
                 "https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-ai-security"),
    "msrc_xpia": ("Microsoft Security Response Center blog: How Microsoft defends against indirect prompt injection attacks (July 2025)", "https://www.microsoft.com/msrc/blog/2025/07/how-microsoft-defends-against-indirect-prompt-injection-attacks"),
    "vba_app": ("Microsoft AppSource: Vendor Bank Approvals for Business Central (an example of a third-party approval app)", "https://appsource.microsoft.com/product/dynamics-365-business-central/PUBID.asqit%7CAID.vendor-bank-approvals%7CPAPPID.bbc8c4f4-7736-4a96-a387-637585f36614"),
    "fo_vba": ("Microsoft Learn: Vendor bank account workflow (Dynamics 365 Finance, a different product)", "https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-bank-account-workflow"),
    "pa_approvals": ("Microsoft Learn: Get started with Power Automate approvals (Teams, Outlook and the mobile app)", "https://learn.microsoft.com/en-us/power-automate/get-started-approvals"),
    "flow_trouble": ("Microsoft Learn: Troubleshoot Power Automate flows with Business Central (bulk changes, webhooks)", ML + "business-central/across-flow-troubleshoot"),
    "credit_warn": ("Microsoft Learn training: Set up sales and receivables (Credit Warnings field)", "https://learn.microsoft.com/en-us/training/modules/trade-set-up-dynamics-365-business-central/1-sales-receivables"),
    "manage_flows": ("Microsoft Learn: Manage Power Automate flows in Business Central (Flow entries)", ML + "business-central/dev-itpro/powerplatform/manage-power-automate-flows"),
    "pa_train_doc": ("Microsoft Learn training: Create document approvals with Power Automate", "https://learn.microsoft.com/en-us/training/modules/use-power-automate/6-document-approvals"),
    "pa_mobile": ("Microsoft Learn: Approve requests on your mobile device with Power Automate", "https://learn.microsoft.com/en-us/power-automate/mobile-approvals"),
    "api_rcpt": ("Microsoft Learn: Business Central API v2.0, purchaseReceipt and purchaseReceiptLine resources", ML + "business-central/dev-itpro/api-reference/v2.0/resources/dynamics_purchasereceiptline"),
    "mcp_nonms": ("Microsoft Learn: Connect to the Business Central MCP server with GitHub Copilot CLI and non-Microsoft hosts", ML + "business-central/dev-itpro/ai/use-mcp-server-non-microsoft"),
    "cs_rates": ("Microsoft Learn: Copilot Studio billing rates and management (updated November 2026)", "https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management"),
    "telemetry": ("Microsoft Learn: Business Central telemetry overview (Azure Application Insights signals)", ML + "business-central/dev-itpro/administration/telemetry-overview"),
    "op_limits": ("Microsoft Learn: Operational limits for Business Central online (API, OData, webhooks)", ML + "business-central/dev-itpro/administration/operational-limits-online"),
    "webhooks": ("Microsoft Learn: Working with webhooks in Business Central (API v2.0 subscriptions)", ML + "business-central/dev-itpro/api-reference/v2.0/dynamics-subscriptions"),
    "shopify": ("Microsoft Learn: Shopify Connector overview", ML + "business-central/shopify/shopify-connector-overview"),
    "shopify_orders": ("Microsoft Learn: Synchronize and fulfill sales orders (Shopify Connector)", ML + "business-central/shopify/synchronize-orders"),
    "shopify_faq": ("Microsoft Learn: Shopify Connector FAQ for technical details", ML + "business-central/shopify/shopify-faq"),
    "vt_overview": ("Microsoft Learn: Power Platform integration with Business Central via virtual tables", ML + "business-central/dev-itpro/powerplatform/powerplat-overview"),
    "vt_faq": ("Microsoft Learn: Business Central virtual tables FAQ", ML + "business-central/dev-itpro/powerplatform/powerplat-faq"),
    "edoc_setup": ("Microsoft Learn: Set up e-documents (E-Documents framework, PEPPOL)", ML + "business-central/finance-how-setup-edocuments"),
    "edoc_over": ("Microsoft Learn: E-documents overview (supported localizations)", ML + "business-central/finance-edocuments-overview"),
    "pbi_apps": ("Microsoft Learn: Power BI apps by functional area in Business Central", ML + "business-central/across-powerbi-apps-by-functional-area"),
    "pbi_faq": ("Microsoft Learn: Power BI apps for Business Central, installation and licences", ML + "business-central/across-working-with-powerbi"),
    "aida": ("Lexpert: AI laws update, what now after the Artificial Intelligence and Data Act (2026)", "https://www.lexpert.ca/news/technology-law/ai-laws-update-what-now-after-artificial-intelligence-and-data-act/394712"),
    "c36": ("DLA Piper: Canada tables Bill C-36, the Protecting Privacy and Consumer Data Act (17 June 2026)", "https://www.dlapiper.com/en-us/insights/publications/2026/06/canada-tables-bill-c36-the-protecting-privacy-and-consumer-data-act"),
    "ai_for_all": ("Fasken: Canada's National AI Strategy, AI for All (August 2026)", "https://www.fasken.com/en/knowledge/2026/08/canada-s-national-ai-strategy"),
    "vt_admin": ("Microsoft Learn: Business Central virtual table for Dataverse admin reference (Microsoft Entra applications page)", ML + "business-central/dev-itpro/powerplatform/powerplat-admin-reference"),
    "enable_ai": ("Microsoft Learn: Configure Copilot and agent capabilities (Copilot & agent capabilities page)", ML + "business-central/enable-ai"),
    "c36_status": ("LEGISinfo: Bill C-36 (45th Parliament, 1st session), status December 2026", "https://www.parl.ca/legisinfo/en/bill/45-1/c-36"),
    "ai_for_all_dla": ("DLA Piper: Canada unveils national AI strategy (June 2026)", "https://www.dlapiper.com/en-us/insights/publications/2026/06/canada-unveils-national-ai-strategy"),
    "bc_pipa": ("Office of the Information and Privacy Commissioner for British Columbia: Personal Information Protection Act (PIPA)", "https://www.oipc.bc.ca/for-private-organizations/"),
    "shopify_start": ("Microsoft Learn: Get started with the Shopify Connector", ML + "business-central/shopify/get-started"),
    "cs_nomaker": ("Microsoft Learn: Configure Copilot Studio agents to use end-user credentials instead of maker credentials", "https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-no-maker-authentication"),
    "be_overview": ("Microsoft Learn: Business events overview (Business Central catalog of business events)", ML + "business-central/dev-itpro/developer/business-events-overview"),
    "pa_train_appr": ("Microsoft Learn training: Create customer, vendor and item approvals in Power Automate", "https://learn.microsoft.com/en-us/training/modules/use-power-automate/4-item-approvals"),
    "po_walk": ("Microsoft Learn: Walkthrough, set up and use a purchase approval workflow", ML + "business-central/walkthrough-setting-up-and-using-a-purchase-approval-workflow"),
    "pa_errors": ("Microsoft Learn: Power Automate coding guidelines, error handling", "https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/error-handling"),
    "pa_owner": ("Microsoft Learn: Change the owner of a cloud flow", "https://learn.microsoft.com/en-us/power-automate/change-cloud-flow-owner"),
    "pa_orphan": ("Microsoft Learn: Manage orphaned flows when the owner leaves the organization", "https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/flow-management/manage-orphan-flow-when-owner-leaves-org"),
    "pa_access": ("Microsoft Learn: Understand flow ownership and access (user or service principal)", "https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-access-to-flows"),
    "pp_limits": ("Microsoft Learn: Power Platform request limits and allocations (updated November 2026)", "https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations"),
    "api_aged": ("Microsoft Learn: Business Central API v2.0, agedAccountsReceivables resource", ML + "business-central/dev-itpro/api-reference/v2.0/resources/dynamics_agedaccountsreceivable"),
    "defender_pi": ("Microsoft Tech Community: Defending the inbox against prompt injection attacks (Defender for Office 365)",
                    "https://techcommunity.microsoft.com/t5/microsoft-defender-for-office/defending-the-inbox-against-prompt-injection-attacks/ba-p/4534636"),
    "copilot_over": ("Microsoft Learn: Copilot in Business Central overview and FAQ", ML + "business-central/copilot-overview"),
    "bank_rec": ("Microsoft Learn: Complete bank account reconciliation faster with Copilot",
                 ML + "release-plan/2024wave2/smb/dynamics365-business-central/complete-bank-account-reconciliation-faster-copilot"),
    "analysis": ("Microsoft Learn: Use enhanced analysis assist with Copilot",
                 ML + "release-plan/2025wave2/smb/dynamics365-business-central/use-enhanced-analysis-assist-copilot"),
    "region": ("Microsoft Learn: Copilot and agents country/region availability and supported languages",
               ML + "business-central/copilot-agents-region-language-availability"),
    "mdw_bundle": ("MSDynamicsWorld: Business Central's AI agents run on consumption billing, what it means for your 2027 budget",
                   "https://msdynamicsworld.com/node/38896"),
    "billing": ("Microsoft Learn: Manage consumption-based billing for agent capabilities (updated November 2026)",
                ML + "business-central/dev-itpro/administration/tenant-admin-center-manage-consumption-billing"),
    "lic_news": ("Microsoft Licensing: Dynamics 365 agents, Copilot Credit usage by task complexity (3 December 2026)",
                 "https://www.microsoft.com/en-us/licensing/news/d365agents-copilot-credits"),
    "credits": ("Microsoft Learn: Copilot Credits overview (pay-as-you-go and capacity packs)",
                "https://learn.microsoft.com/en-us/microsoft-copilot-studio/copilot-credits-overview"),
    "cc_guide": ("Microsoft licensing guidance: Copilot Credits (purchase options, monitoring and spend policies)",
                 "https://www.microsoft.com/licensing/guidance/Copilot-Credits"),
    "pa_canada": ("Microsoft Learn: Use Payables Agent in more countries and regions (Canada, January 2026)",
                  ML + "release-plan/2025wave2/smb/dynamics365-business-central/use-payables-agent-more-countries-regions"),
    "pa_faq": ("Microsoft Learn: FAQ for Payables Agent", ML + "business-central/faqs-payables-agent"),
    "pa_over": ("Microsoft Learn: Payables Agent overview", ML + "business-central/payables-agent"),
    "pa_setup": ("Microsoft Learn: Set up Payables Agent", ML + "business-central/payables-agent-setup"),
    "plan_w2": ("Microsoft Learn: What's new and planned, 2025 release wave 2 (Payables Agent PO matching, MCP server)",
                ML + "release-plan/2025wave2/smb/dynamics365-business-central/use-payments-e-document-framework"),
    "plan_feat": ("Microsoft Learn: What's new and planned, 2026 release wave 1 (agents, MCP server, Expense Agent)",
                  ML + "release-plan/2026wave1/smb/dynamics365-business-central/planned-features"),
    "soa_26": ("Microsoft Learn: Update 26.0, Sales Order Agent in Canada and other regions",
               ML + "business-central/dev-itpro/whatsnew/whatsnew-update-26-0"),
    "soa_multi": ("Microsoft 365 roadmap RM578065: Run multiple Sales Order Agents per company (generally available July 2026)",
                  "https://mc.merill.net/message/RM578065"),
    "mdw_cost": ("MSDynamicsWorld: Business Central's Payables Agent vs a human AP clerk, cost-per-invoice math for 2026",
                 "https://msdynamicsworld.com/node/39341"),
    "stoneridge": ("Stoneridge Software: Business Central Wave 2 2026, agents propose, people decide (26 October 2026)",
                   "https://stoneridgesoftware.com/business-central-wave-2-2026-ai-copilot-ready-for-monday/"),
}


def cite(*keys):
    for k in keys: assert k in SOURCES, k
    return "".join(f"@@CITE:{k}@@" for k in keys)


def finalize(body):
    order = []
    for kind in ("Table", "Figure"):  # number captions in reading order, not build order
        cnt = iter(range(1, 1000))
        body = re.sub(rf"<b>{kind} \d+\.</b>", lambda m: f"<b>{kind} {next(cnt)}.</b>", body)

    def rep(mo):
        k = mo.group(1)
        if k not in order: order.append(k)
        n = order.index(k) + 1
        return f'<sup class="cite"><a href="#src-{n}" aria-label="Source {n}">[{n}]</a></sup>'
    return re.sub(r"@@CITE:(\w+)@@", rep, body), order


def sources_html(order, checked="16 December 2026"):
    li = "".join(f'<li id="src-{i}"><a href="{SOURCES[k][1]}" rel="noopener" target="_blank">{SOURCES[k][0]}</a></li>'
                 for i, k in enumerate(order, 1))
    return (f'<h2 id="sources">Sources and dates</h2>\n'
            f'<aside class="asof"><p><b>Checked {checked}.</b> Business Central changes every month: Microsoft now ships '
            'features continuously, and prices, preview status and country availability move. Prices are Microsoft and vendor '
            'list prices in US dollars unless marked CAD, before tax and partner discounts. Chmltech is not a Microsoft partner '
            'or reseller and is paid by no vendor named here. Nothing here is legal, tax or licensing advice: confirm with '
            'Microsoft or your partner before you buy.</p></aside>\n'
            f'<ol class="ec-src">{li}</ol>')


def plink(part, text=None):
    t = text or "Part&nbsp;" + str(part)
    return f'<a href="{SLUGS[part]}.html">{t}</a>' if part in LIVE else t


def series_box(part):
    items = ""
    for p, t in PARTS:
        if p == part: items += f'<li class="cur">{t} <em>(this article)</em></li>'
        elif p in LIVE: items += f'<li>{plink(p, t)}</li>'
        else: items += f'<li>{t} <em>(coming next)</em></li>'
    return f'<div class="ec-series"><p>{SER_NAME}: eight parts</p><ol>{items}</ol></div>'


def series_nav(part):
    prev = f'<a href="{SLUGS[part-1]}.html">← Part&nbsp;{part-1}: {SERIES[part-1]}</a>' if part > 1 else ""
    nxt = (f'<a class="ec-fwd" href="{SLUGS[part+1]}.html">Next: Part&nbsp;{part+1}, {SERIES[part+1]} →</a>'
           if part < OF and part + 1 in LIVE else
           (f'<span class="ec-fwd">Coming next: Part&nbsp;{part+1}, {SERIES[part+1]}</span>' if part < OF else ""))
    return f'<div class="ec-next">{prev}{nxt}</div>'


# ---------- HTML helpers ----------
class Fig:
    def __init__(self):
        self.n = 0
        self.t = 0

    def figure(self, svg, caption):
        self.n += 1
        return (f'<figure class="fig"><div class="fig-body">{svg}</div>'
                f'<figcaption><b>Figure {self.n}.</b> {caption}</figcaption></figure>')

    def table(self, head, rows, caption, num_cols=None, foot=None, cls=""):
        self.t += 1
        num_cols = num_cols if num_cols is not None else list(range(1, len(head)))
        th = "".join(f'<th scope="col" class="{"num" if i in num_cols else ""}">{h}</th>' for i, h in enumerate(head))
        body = ""
        for r in rows:
            strong = isinstance(r, tuple) and len(r) == 2 and r[0] == "b"
            cells = r[1] if strong else r
            tds = "".join(f'<td class="{"num" if i in num_cols else ""}">{c}</td>' for i, c in enumerate(cells))
            body += f'<tr class="{"total" if strong else ""}">{tds}</tr>'
        tf = f'<p class="tnote">{foot}</p>' if foot else ""
        return (f'<div class="tbl {cls}"><table><caption class="tcap"><b>Table {self.t}.</b> {caption}</caption>'
                f'<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>{tf}</div>')


def callout(title, body, kind="key"):
    return f'<aside class="callout {kind}"><p class="ct">{title}</p>{body}</aside>'


def stats(items):
    """Key-number strip: items = [(value, label, note)]."""
    cells = "".join(f'<div class="st"><span class="sv">{v}</span><span class="sl2">{l}</span><span class="sn">{n}</span></div>' for v, l, n in items)
    return f'<div class="ec-stats" role="list">{cells}</div>'


def slider(id_, label, mn, mx, step, val, unit="", fmt="num"):
    return (f'<div class="sl"><label for="{id_}">{label}</label>'
            f'<input type="range" id="{id_}" min="{mn}" max="{mx}" step="{step}" value="{val}" data-fmt="{fmt}" data-unit="{unit}">'
            f'<output for="{id_}" id="{id_}_o"></output></div>')


def calc(title, intro, presets, sliders_html, outputs_html):
    pre = ('<div class="presets"><span>Load example:</span>'
           + "".join(f'<button type="button" data-preset="{k}">{html.escape(v)}</button>' for k, v in presets) + "</div>")
    return (f'<section class="calc" aria-label="{html.escape(title)}"><p class="calc-t">{title}</p>'
            f'<p class="calc-i">{intro}</p>{pre}<div class="calc-grid"><div class="calc-in">{sliders_html}</div>'
            f'<div class="calc-out" aria-live="polite">{outputs_html}</div></div></section>')


def kpi(id_, label, sub=""):
    s = f'<span class="ks">{sub}</span>' if sub else ""
    return f'<div class="kpi"><span class="kl">{label}</span><span class="kv" id="{id_}">–</span>{s}</div>'


# ---------- SVG helpers ----------
C = dict(navy="#0b2545", teal="#0e7f78", amber="#e9a23b", red="#c8553d", blue="#3d6fb6",
         grey="#8a94a6", light="#e8edf3", ink="#1d2733", mute="#5b6676", green="#2e8b57")


def svg_open(w, h, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter, Segoe UI, Arial, sans-serif">')


def txt(x, y, s, size=13, fill=None, anchor="start", weight="400", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["ink"]}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{st}>{s}</text>')


def rect(x, y, w, h, fill, rx=2, extra=""):
    if w < 0: x, w = x + w, -w
    if h < 0: y, h = y + h, -h
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke=None, sw=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["grey"]}" stroke-width="{sw}"{d}/>'


def circle(x, y, r, fill, stroke="none", sw=0):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


# ---------- diagram helpers (boxes, right-angle arrows, swim lanes) ----------
def defs(uid, color=None):
    c = color or C["ink"]
    return (f'<defs><marker id="ah-{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker></defs>')


def box(x, y, w, h, text, fill="#ffffff", stroke=None, size=12, weight="500", tcolor=None, rx=6, dash=""):
    """Rounded box with centred text; '|' splits lines."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
         f'stroke="{stroke or C["navy"]}" stroke-width="1.3"{d}/>')
    lines = text.split("|")
    lh = size * 1.25
    y0 = y + h / 2 - (len(lines) - 1) * lh / 2 + size * 0.35
    for i, t in enumerate(lines):
        s += txt(x + w / 2, y0 + i * lh, t, size, tcolor or C["ink"], "middle", weight)
    return s


def diamond(cx, cy, w, h, text, fill="#fff7e6", stroke=None, size=12):
    pts = f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}"
    s = f'<polygon points="{pts}" fill="{fill}" stroke="{stroke or C["amber"]}" stroke-width="1.4"/>'
    lines = text.split("|")
    lh = size * 1.25
    y0 = cy - (len(lines) - 1) * lh / 2 + size * 0.35
    for i, t in enumerate(lines):
        s += txt(cx, y0 + i * lh, t, size, C["ink"], "middle", "600")
    return s


def path(points, uid, color=None, sw=1.5, dash=""):
    """Polyline of right-angle legs ending in an arrowhead. points: [(x,y), ...]."""
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{color or C["ink"]}" stroke-width="{sw}"{da} '
            f'marker-end="url(#ah-{uid})"/>')


def swimlane(uid, label, lanes, steps, edges, cols, lane_h=88, col_w=134, bw=100, bh=66, head=102, top=8, fs=13.5, key=True, ai_label="Agent"):
    """Swim lane diagram. lanes: names top to bottom. steps: {id: (lane, col, text, kind)} with kind in
    '', 'sys', 'ai', 'human', 'end'. edges: [(a, b, label)]: right face to left face, right-angle legs;
    a step in the same column (other lane) is joined bottom/top."""
    fills = {"": "#ffffff", "sys": "#eef3fb", "ai": "#e6f4f1", "human": "#fff7e6", "end": "#f1f3f6"}
    strokes = {"": C["navy"], "sys": C["blue"], "ai": C["teal"], "human": C["amber"], "end": C["grey"]}
    W = head + cols * col_w + 10
    H = top + len(lanes) * lane_h + (40 if key else 8)
    s = svg_open(W, H, label) + defs(uid)
    for i, name in enumerate(lanes):
        y = top + i * lane_h
        s += rect(0, y, W, lane_h, "#fbfcfe" if i % 2 == 0 else "#f4f6fa", 0)
        s += line(0, y, W, y, C["light"], 1)
        s += rect(0, y, head - 10, lane_h, "#e8edf3", 0)
        for j, part in enumerate(name.split("|")):
            s += txt((head - 10) / 2, y + lane_h / 2 + 5 + (j - (len(name.split('|')) - 1) / 2) * 17, part, 14, C["navy"], "middle", "700")
    s += line(0, top + len(lanes) * lane_h, W, top + len(lanes) * lane_h, C["light"], 1)
    pos = {}
    for k, (ln, col, text, kind) in steps.items():
        x = head + col * col_w + (col_w - bw) / 2
        y = top + ln * lane_h + (lane_h - bh) / 2
        pos[k] = (x, y)
        s += box(x, y, bw, bh, text, fills[kind], strokes[kind], fs)
    for a, b, lab in edges:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        ca, cb = steps[a][1], steps[b][1]
        if ca == cb:                                    # same column: vertical leg between lanes
            x = xa + bw / 2
            if yb > ya: pts = [(x, ya + bh), (x, yb)]
            else: pts = [(x, ya), (x, yb + bh)]
            s += path(pts, uid)
            if lab: s += txt(x + 6, (pts[0][1] + pts[1][1]) / 2 + 4, lab, 10.5, C["mute"])
        else:
            x1, y1 = xa + bw, ya + bh / 2
            x2, y2 = xb, yb + bh / 2
            if abs(y1 - y2) < 0.5:
                pts = [(x1, y1), (x2, y2)]
            else:
                mx = x1 + (x2 - x1) / 2 if cb == ca + 1 else x1 + (col_w - bw) / 2
                pts = [(x1, y1), (mx, y1), (mx, y2), (x2, y2)]
            s += path(pts, uid)
            if lab: s += txt((x1 + x2) / 2, min(y1, y2) - 6, lab, 10.5, C["mute"], "middle")
    if key:
        lg, _ = legend([("#ffffff", C["navy"], "Person, manual"), ("#e6f4f1", C["teal"], ai_label),
                        ("#fff7e6", C["amber"], "Person reviews or approves"), ("#eef3fb", C["blue"], "Business Central")],
                       head, H - 12, 13)
        s += lg
    return s + "</svg>"


def legend(items, x, y, size=11.5):
    """items: [(fill, stroke, label)] drawn left to right; returns (svg, end_x)."""
    s = ""
    for f, st, lab in items:
        s += f'<rect x="{x}" y="{y-10}" width="16" height="12" rx="3" fill="{f}" stroke="{st}" stroke-width="1.2"/>'
        s += txt(x + 22, y, lab, size, C["mute"])
        x += 30 + len(lab) * size * 0.55
    return s, x
