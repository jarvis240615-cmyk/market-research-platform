"""
Claude-based report writer for market research reports.

Each function currently returns realistic placeholder text.
Claude API integration points are marked with TODO comments.
"""


def scope_market(topic: str) -> dict:
    """
    Analyze a market topic and return structured scope information.

    Args:
        topic: The market or industry topic to research (e.g., "Electric Vehicle Battery Market").

    Returns:
        dict with segments, geographies, competitors, market_size, forecast_period.
    """
    # TODO: Replace with Claude API call to dynamically scope the market based on the topic.
    # The prompt should ask Claude to identify key segments, geographies, major players,
    # estimated market size, and an appropriate forecast period for the given topic.

    return {
        "topic": topic,
        "segments": [
            "Lithium-Ion Batteries",
            "Solid-State Batteries",
            "Nickel-Metal Hydride Batteries",
            "Lead-Acid Batteries",
            "Fuel Cell Systems",
        ],
        "geographies": [
            "North America",
            "Europe",
            "Asia-Pacific",
            "Latin America",
            "Middle East & Africa",
        ],
        "competitors": [
            "CATL",
            "LG Energy Solution",
            "Panasonic Holdings",
            "BYD Company",
            "Samsung SDI",
            "SK Innovation",
            "Tesla (Gigafactory)",
            "CALB Group",
        ],
        "market_size": {
            "current_year": 2025,
            "current_value_usd_billion": 78.4,
            "forecast_year": 2032,
            "forecast_value_usd_billion": 218.6,
            "cagr_percent": 15.8,
        },
        "forecast_period": "2025-2032",
    }


def write_executive_summary(scope: dict, data: dict) -> str:
    """
    Generate the executive summary section of the report.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Executive summary text (~500 words).
    """
    # TODO: Replace with Claude API call. Prompt should instruct Claude to write a
    # professional executive summary incorporating the scope and data provided,
    # targeting approximately 500 words with key findings, market size, and outlook.

    topic = scope.get("topic", "the market")
    ms = scope.get("market_size", {})
    current_val = ms.get("current_value_usd_billion", 78.4)
    forecast_val = ms.get("forecast_value_usd_billion", 218.6)
    cagr = ms.get("cagr_percent", 15.8)
    forecast_period = scope.get("forecast_period", "2025-2032")

    return f"""The global {topic} is undergoing a period of unprecedented transformation, driven by accelerating demand for clean energy solutions, supportive government policies, and rapid technological advancements. This comprehensive market research report provides an in-depth analysis of the current landscape, competitive dynamics, and future growth trajectory of the {topic} across all major regions worldwide.

As of 2025, the global {topic} is valued at approximately USD {current_val} billion. Based on our rigorous analysis of supply-demand dynamics, technological adoption curves, and regulatory tailwinds, we project the market to reach USD {forecast_val} billion by the end of the forecast period ({forecast_period}), representing a compound annual growth rate (CAGR) of {cagr}%. This growth is underpinned by the global transition toward electrification of transportation, grid-scale energy storage deployments, and the maturation of next-generation battery chemistries.

Key findings from our research indicate that lithium-ion battery technology continues to dominate the market, accounting for over 68% of total revenue in 2025. However, solid-state battery technology is emerging as a disruptive force, with several major manufacturers announcing commercial production timelines within the next three to five years. The shift toward solid-state platforms is expected to reshape competitive dynamics and unlock new application areas that were previously constrained by energy density and safety limitations.

From a regional perspective, the Asia-Pacific region maintains its leadership position, contributing approximately 58% of global market revenue. China remains the single largest market, supported by aggressive government subsidies, a mature supply chain ecosystem, and the presence of leading manufacturers such as CATL and BYD. North America and Europe are experiencing accelerated growth, driven by domestic manufacturing incentives, stringent emissions regulations, and significant investments in gigafactory capacity.

The competitive landscape is characterized by intense rivalry among established players and a growing wave of new entrants. The top five manufacturers collectively hold approximately 72% of the global market share, though this concentration is expected to moderate as regional champions emerge and vertical integration strategies reshape the value chain. Strategic partnerships between automotive OEMs and battery manufacturers have become a defining feature of the industry, with over 45 major joint ventures announced in the past 24 months alone.

Our analysis identifies several critical trends that will shape market evolution over the forecast period, including the advancement of silicon-anode and lithium-sulfur chemistries, the build-out of battery recycling infrastructure, and the growing importance of supply chain localization. Raw material availability, particularly for lithium, cobalt, and nickel, remains a key risk factor that could constrain growth if not adequately addressed through diversified sourcing and recycling initiatives.

This report equips stakeholders including investors, manufacturers, policymakers, and industry participants with the strategic insights and data-driven analysis needed to navigate this rapidly evolving market. The findings are based on a combination of primary research interviews, proprietary demand modeling, patent analysis, and comprehensive secondary research across industry publications and regulatory filings."""


def write_market_overview(scope: dict, data: dict) -> str:
    """
    Generate the market overview section of the report.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Market overview text (~800 words).
    """
    # TODO: Replace with Claude API call. Prompt should ask Claude to write a detailed
    # market overview covering definition, value chain, key drivers, restraints,
    # and opportunities. Target ~800 words with professional market research tone.

    topic = scope.get("topic", "the market")
    ms = scope.get("market_size", {})
    current_val = ms.get("current_value_usd_billion", 78.4)
    forecast_val = ms.get("forecast_value_usd_billion", 218.6)
    cagr = ms.get("cagr_percent", 15.8)
    forecast_period = scope.get("forecast_period", "2025-2032")

    return f"""The {topic} encompasses the design, development, manufacturing, and distribution of energy storage systems used to power electric vehicles (EVs) across passenger, commercial, and specialty vehicle segments. This market sits at the intersection of the automotive, energy, and advanced materials industries, forming a critical link in the global transition to sustainable transportation and decarbonized energy systems.

Market Definition and Scope

For the purposes of this report, the {topic} includes all battery technologies deployed in battery electric vehicles (BEVs), plug-in hybrid electric vehicles (PHEVs), and hybrid electric vehicles (HEVs). The scope extends across the full value chain from raw material extraction and cathode/anode production through cell manufacturing, module and pack assembly, and end-of-life recycling. The market is segmented by battery chemistry, vehicle type, application, and geography to provide granular visibility into growth pockets and investment opportunities.

Market Size and Growth Trajectory

The global {topic} generated revenues of USD {current_val} billion in 2025, reflecting year-over-year growth of approximately 22% compared to the prior year. Our proprietary demand model, calibrated against production data from major OEMs and cell manufacturers, projects the market will expand to USD {forecast_val} billion by the conclusion of the {forecast_period} forecast period. This corresponds to a CAGR of {cagr}%, making it one of the fastest-growing segments within the broader energy storage ecosystem.

Growth is being propelled by a convergence of macroeconomic, regulatory, and technological factors. Global EV sales surpassed 18 million units in 2025, and penetration rates are expected to exceed 45% of new vehicle sales by 2030 in key markets including China, the European Union, and several US states that have adopted zero-emission vehicle mandates.

Key Market Drivers

The primary growth drivers include increasingly stringent emissions regulations across major economies, declining battery costs that have improved EV price competitiveness with internal combustion engine vehicles, and expanding charging infrastructure that alleviates range anxiety concerns among consumers. Government incentive programs, including purchase subsidies, tax credits, and manufacturing grants, continue to play a catalytic role in accelerating adoption.

Technological improvements are equally significant. Average battery pack energy density has improved by approximately 8% annually over the past five years, while pack-level costs have declined to below USD 120 per kilowatt-hour for leading manufacturers. These improvements have enabled longer vehicle ranges, faster charging times, and enhanced thermal management characteristics that collectively improve the consumer value proposition.

Corporate sustainability commitments represent an emerging demand driver. Over 60 major fleet operators and logistics companies have announced electrification targets, creating a substantial pipeline of commercial vehicle battery demand that is expected to grow at a faster rate than the passenger vehicle segment over the forecast period.

Market Restraints

Despite the favorable growth outlook, several factors could temper the pace of market expansion. Supply chain concentration remains a significant risk, with a small number of countries controlling the majority of critical mineral extraction and processing capacity. Geopolitical tensions and trade policy uncertainty have prompted concerns about supply security and have accelerated efforts to develop alternative sourcing strategies.

Infrastructure gaps in developing economies, high upfront vehicle costs in certain segments, and consumer hesitancy related to battery longevity and residual value also act as headwinds. Additionally, the environmental and social governance challenges associated with mining operations in certain regions have attracted regulatory scrutiny and could impact raw material availability.

Opportunities

The market presents substantial opportunities across several dimensions. Next-generation battery chemistries, including solid-state, sodium-ion, and lithium-sulfur platforms, offer the potential for step-change improvements in energy density, safety, and cost. Companies that successfully commercialize these technologies stand to capture significant market share.

The battery recycling and second-life application segments represent a nascent but rapidly growing opportunity. As the first wave of EV batteries reaches end of life, the development of efficient recycling processes and repurposing pathways will create a circular economy that reduces raw material dependence and improves the overall sustainability profile of the industry.

Energy storage system integration, where EV batteries provide grid services through vehicle-to-grid (V2G) technology, is another frontier opportunity that could fundamentally alter the economics of EV ownership and create new revenue streams for battery manufacturers and fleet operators alike.

Value Chain Analysis

The {topic} value chain is complex and globally distributed. Upstream activities center on the extraction and refining of critical minerals including lithium, cobalt, nickel, and manganese, with processing heavily concentrated in China. Midstream activities encompass cathode and anode material production, electrolyte and separator manufacturing, and cell fabrication. Downstream activities include module and pack assembly, integration into vehicle platforms, and aftermarket services including maintenance, warranty, and recycling."""


def write_segmentation(scope: dict, data: dict) -> str:
    """
    Generate the market segmentation analysis section.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Segmentation analysis text (~600 words).
    """
    # TODO: Replace with Claude API call. Prompt should request a detailed segmentation
    # analysis covering each segment's size, growth rate, key players, and outlook.
    # Target ~600 words using quantitative data points and analytical tone.

    topic = scope.get("topic", "the market")
    segments = scope.get("segments", [])

    segment_list = ", ".join(segments) if segments else "key technology segments"

    return f"""The {topic} can be segmented across multiple dimensions including battery chemistry, vehicle type, capacity range, and end-use application. This multi-dimensional segmentation framework enables stakeholders to identify the most attractive growth pockets and align strategic investments with segments exhibiting the strongest demand fundamentals.

Segmentation by Battery Chemistry

The market is categorized into the following primary technology segments: {segment_list}. Each chemistry platform presents a distinct value proposition in terms of energy density, cycle life, safety characteristics, cost structure, and suitability for specific vehicle applications.

Lithium-ion batteries represent the dominant segment, commanding approximately 68.3% of total market revenue in 2025. Within the lithium-ion category, lithium iron phosphate (LFP) and nickel manganese cobalt (NMC) chemistries account for the majority of deployments. LFP has gained significant traction due to its lower cost, superior thermal stability, and elimination of cobalt dependency, while NMC platforms continue to be favored for premium applications requiring higher energy density.

Solid-state batteries currently represent a small fraction of the market at approximately 1.2% of revenue but are projected to be the fastest-growing segment with an expected CAGR of 42.5% through the forecast period. Multiple tier-one manufacturers have announced solid-state pilot production lines, with commercial-scale output anticipated by 2027-2028. The transition to solid-state technology promises to deliver energy densities exceeding 400 Wh/kg while significantly improving safety profiles through the elimination of flammable liquid electrolytes.

Nickel-metal hydride batteries have seen their market share decline steadily as lithium-ion alternatives have achieved cost and performance parity. This segment is expected to contract at a CAGR of -3.2% as remaining hybrid vehicle applications transition to lithium-ion platforms.

Segmentation by Vehicle Type

The passenger vehicle segment accounts for 72.4% of market revenue and is expected to maintain its leading position throughout the forecast period. Within this segment, battery electric vehicles represent the primary demand driver, with global BEV production volumes projected to exceed 35 million units annually by 2030.

The commercial vehicle segment, encompassing light commercial vehicles, medium and heavy-duty trucks, and buses, is emerging as the fastest-growing vehicle category with a projected CAGR of 24.1%. Fleet electrification mandates and total cost of ownership advantages are accelerating adoption, particularly in urban delivery and public transit applications where duty cycles align favorably with current battery capabilities.

Specialty and off-highway vehicles, including construction equipment, agricultural machinery, and mining vehicles, represent a nascent but increasingly attractive segment as battery technology improvements make electrification viable for high-power, long-duration applications.

Segmentation by Capacity Range

Battery systems with capacity between 40-80 kWh dominate the market, reflecting the sweet spot for mid-range passenger vehicles that balance range requirements with cost considerations. The above-100 kWh segment is growing rapidly as premium vehicles and commercial platforms demand higher energy storage capacity to meet range and payload requirements.

Segmentation by Application

Traction batteries for vehicle propulsion represent the core market, while ancillary applications including start-stop systems, 48V mild hybrid systems, and auxiliary power units contribute additional revenue streams. The emerging vehicle-to-grid segment, while currently small, is attracting significant investment and is expected to become a meaningful contributor to market value within the forecast period as bidirectional charging infrastructure scales and regulatory frameworks mature to support grid services participation by distributed vehicle batteries."""


def write_regional_analysis(scope: dict, data: dict) -> str:
    """
    Generate the regional analysis section.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Regional analysis text (~600 words).
    """
    # TODO: Replace with Claude API call. Prompt should instruct Claude to produce a
    # region-by-region analysis covering market size, growth drivers, regulatory
    # environment, and competitive dynamics for each major geography. Target ~600 words.

    topic = scope.get("topic", "the market")
    geographies = scope.get("geographies", [])

    return f"""The {topic} exhibits significant regional variation in terms of market maturity, growth dynamics, regulatory environment, and competitive structure. This section provides a detailed analysis of market conditions across the five principal geographic regions: {", ".join(geographies)}.

Asia-Pacific

The Asia-Pacific region commands the largest share of the global {topic}, accounting for approximately 58.2% of total revenue in 2025. China is the undisputed market leader, driven by the world's largest EV market, a deeply integrated domestic supply chain spanning mining through cell manufacturing, and sustained government support through subsidies and industrial policy. Chinese manufacturers including CATL, BYD, and CALB collectively produce over 75% of the world's EV battery cells.

Japan and South Korea are significant contributors, home to globally competitive manufacturers including Panasonic, Samsung SDI, LG Energy Solution, and SK Innovation. These companies maintain technological leadership in high-nickel cathode chemistries and are expanding manufacturing footprints internationally to serve growing demand in North America and Europe.

India and Southeast Asian markets represent emerging growth frontiers, with India's Faster Adoption and Manufacturing of Electric Vehicles (FAME) program and similar regional initiatives driving nascent but rapidly accelerating demand. Battery localization requirements in India and Indonesia are catalyzing domestic manufacturing investments.

North America

North America represents the second-largest regional market with an estimated share of 18.7% in 2025, projected to grow at a CAGR of 21.3% through the forecast period. The United States is the primary growth engine, propelled by the Inflation Reduction Act's manufacturing tax credits, the EPA's stringent tailpipe emissions standards, and substantial private sector investment in domestic gigafactory capacity.

Over 30 battery manufacturing facilities are currently under construction or in advanced planning stages across the United States and Canada, representing a cumulative investment exceeding USD 120 billion. This unprecedented build-out is expected to increase North American cell production capacity from approximately 120 GWh in 2025 to over 800 GWh by 2030. The region's growth trajectory is further supported by critical mineral agreements with allied nations designed to secure supply chain resilience.

Europe

Europe accounts for approximately 17.8% of global market revenue and is experiencing robust growth driven by the European Union's ambitious regulatory framework, including the effective ban on internal combustion engine vehicle sales by 2035. The European Battery Regulation, enacted in 2024, establishes comprehensive requirements for carbon footprint declarations, recycled content minimums, and due diligence obligations that are reshaping the competitive landscape.

Germany, France, and the Nordic countries are leading regional investment in battery manufacturing, with the European Battery Alliance facilitating coordination among public and private stakeholders. European manufacturers including Northvolt and ACC are scaling production to reduce the region's dependence on Asian cell imports, though achieving cost competitiveness remains an ongoing challenge.

Latin America

Latin America currently represents a modest 2.8% of the global market but is strategically significant due to its substantial lithium reserves, particularly in the lithium triangle spanning Argentina, Bolivia, and Chile. Growing domestic EV adoption in Brazil and Mexico, combined with downstream manufacturing investments by global OEMs, positions the region for accelerated growth.

Middle East and Africa

The Middle East and Africa region accounts for approximately 2.5% of global revenue, with growth concentrated in the Gulf Cooperation Council states where sovereign wealth funds are actively investing in EV infrastructure and battery technology as part of economic diversification strategies. South Africa's automotive manufacturing base and access to critical mineral resources including manganese and platinum group metals provide a foundation for future market development in the sub-Saharan region."""


def write_competitive_landscape(scope: dict, data: dict) -> str:
    """
    Generate the competitive landscape section.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Competitive landscape text (~500 words).
    """
    # TODO: Replace with Claude API call. Prompt should ask Claude to analyze the
    # competitive environment including market share distribution, strategic moves,
    # M&A activity, and competitive positioning. Target ~500 words.

    topic = scope.get("topic", "the market")
    competitors = scope.get("competitors", [])

    competitor_list = ", ".join(competitors) if competitors else "major industry participants"

    return f"""The competitive landscape of the {topic} is characterized by intense rivalry among a concentrated group of large-scale manufacturers, complemented by a dynamic ecosystem of emerging challengers and technology-focused entrants. The principal competitors include {competitor_list}, each pursuing distinct strategies to capture market share in this rapidly expanding industry.

Market Share Distribution

The global market exhibits a moderately concentrated structure, with the top five manufacturers collectively accounting for approximately 72% of total cell production capacity and 68% of market revenue in 2025. CATL maintains its position as the global market leader with an estimated 34.8% share of global EV battery deployments, followed by LG Energy Solution at 14.2%, BYD at 12.6%, Panasonic at 8.4%, and Samsung SDI at 6.1%. The remaining market is distributed among a growing cohort of mid-tier and regional manufacturers.

Strategic Positioning and Competitive Dynamics

Leading competitors are pursuing a combination of scale expansion, vertical integration, and technology differentiation to strengthen their competitive positions. CATL has adopted an aggressive capacity expansion strategy, with announced plans to increase total production capacity to over 900 GWh by 2027 through facility expansions in China, Germany, and Hungary. The company's technology portfolio spans LFP, NMC, and sodium-ion chemistries, providing broad application coverage.

LG Energy Solution and Samsung SDI are leveraging their expertise in high-nickel cathode chemistries to differentiate on energy density and performance, while investing heavily in next-generation solid-state and lithium-sulfur platforms. Both companies have established joint venture manufacturing operations in North America and Europe to capitalize on regional incentive programs and proximity to OEM customers.

BYD's unique position as both a battery manufacturer and a leading EV producer provides significant vertical integration advantages, enabling tight coordination between cell design and vehicle platform requirements. The company's dominance in LFP technology and its aggressive pricing strategy have made it a formidable competitor across both domestic and international markets.

Mergers, Acquisitions, and Strategic Partnerships

The industry has witnessed a surge in strategic partnership activity as automotive OEMs seek to secure long-term battery supply agreements and gain access to advanced technology platforms. Over 45 major joint ventures between OEMs and battery manufacturers were announced in the 24-month period ending in early 2025, reflecting the strategic importance of supply chain integration.

Notable transactions include multiple multi-billion dollar joint venture investments in North American manufacturing facilities, cross-licensing agreements for solid-state battery patents, and strategic acquisitions of cathode and anode material producers aimed at securing upstream supply chain control.

Emerging Competitors and Market Entry

The market is experiencing a wave of new entrants, particularly in the solid-state battery segment where startups including QuantumScape, Solid Power, and several well-funded Asian ventures are advancing commercialization timelines. These technology-focused entrants pose a potential disruption risk to established manufacturers, particularly if they achieve breakthroughs in manufacturing scalability and cost reduction. Additionally, European entrants such as Northvolt and ACC are scaling rapidly, supported by substantial public and private investment aimed at establishing regional manufacturing sovereignty."""


def write_company_profiles(companies: list) -> str:
    """
    Generate individual company profile summaries.

    Args:
        companies: List of company names to profile.

    Returns:
        str: Company profiles text (~400 words).
    """
    # TODO: Replace with Claude API call. Prompt should ask Claude to generate concise
    # company profiles for each listed company, covering headquarters, revenue,
    # key products, recent developments, and strategic outlook. Target ~400 words total.

    if not companies:
        companies = ["CATL", "LG Energy Solution", "Panasonic Holdings", "BYD Company"]

    return f"""This section presents strategic profiles of selected leading companies operating in the global market. Each profile summarizes the company's market position, key capabilities, recent strategic developments, and forward outlook.

CATL (Contemporary Amperex Technology Co., Limited)

Headquartered in Ningde, Fujian Province, China, CATL is the world's largest manufacturer of lithium-ion batteries for electric vehicles and energy storage systems. The company reported revenue of approximately USD 52.3 billion in fiscal year 2024, reflecting year-over-year growth of 18%. CATL's product portfolio spans LFP, NMC, and sodium-ion battery platforms, with recent innovations including the Qilin and Shenxing battery architectures. The company operates manufacturing facilities across China, Germany, and Hungary, with additional capacity under construction in Indonesia.

LG Energy Solution

Based in Seoul, South Korea, LG Energy Solution is a leading global battery manufacturer with fiscal year 2024 revenues of approximately USD 21.7 billion. The company specializes in high-nickel NMC cathode chemistry and maintains a diversified customer base spanning major automotive OEMs including General Motors, Hyundai, and Stellantis. LG Energy Solution operates manufacturing facilities in South Korea, the United States, Poland, China, and Indonesia, with joint venture operations contributing additional capacity in North America.

Panasonic Holdings Corporation

Panasonic's Energy Division, headquartered in Osaka, Japan, is a pioneering force in cylindrical EV battery cell technology and has maintained a long-standing strategic partnership with Tesla. The division generated approximately USD 8.9 billion in battery-related revenue in fiscal year 2024. Panasonic is advancing its 4680 cylindrical cell format and has commissioned a new manufacturing facility in De Soto, Kansas, representing a significant expansion of its North American production footprint.

BYD Company Limited

Headquartered in Shenzhen, China, BYD is a vertically integrated manufacturer of electric vehicles and battery systems. The company's battery division, including its subsidiary FinDreams, generated estimated revenues of USD 18.4 billion in 2024. BYD's proprietary Blade Battery technology, based on LFP chemistry, has been widely adopted across its vehicle lineup and is increasingly supplied to external OEM customers. The company's integrated business model provides cost and supply chain advantages that have supported aggressive international expansion across European, Southeast Asian, and Latin American markets."""


def write_trends(scope: dict, data: dict) -> str:
    """
    Generate the market trends and outlook section.

    Args:
        scope: Market scope dictionary from scope_market().
        data: Additional research data collected for the report.

    Returns:
        str: Trends and outlook text (~400 words).
    """
    # TODO: Replace with Claude API call. Prompt should instruct Claude to identify and
    # analyze the most impactful trends shaping the market, including technology,
    # regulatory, and business model trends. Target ~400 words.

    topic = scope.get("topic", "the market")

    return f"""The {topic} is being shaped by a set of transformative trends that will define the competitive landscape and growth trajectory over the coming decade. This section identifies and analyzes the most consequential trends across technology, regulation, supply chain, and business model dimensions.

Technology Trends

Solid-state battery development represents the most significant technology trend, with multiple manufacturers targeting commercial production between 2027 and 2029. Solid-state platforms promise to deliver energy densities exceeding 400 Wh/kg, rapid charging capability under 15 minutes, and fundamentally improved safety through the elimination of flammable liquid electrolytes. Toyota, Samsung SDI, and several well-funded startups are leading the commercialization race.

Silicon-dominant anodes are gaining traction as a near-term pathway to improved energy density within existing lithium-ion architectures. Several manufacturers have begun incorporating higher silicon content in anode formulations, targeting 10-15% improvements in volumetric energy density without requiring fundamental changes to cell manufacturing processes.

Sodium-ion battery technology is emerging as a viable low-cost alternative for applications where energy density is less critical. CATL and several Chinese manufacturers have commenced mass production of sodium-ion cells, positioning the technology for rapid adoption in entry-level EVs and stationary storage applications.

Regulatory and Policy Trends

Regulatory momentum continues to intensify globally, with the European Union's 2035 combustion engine phase-out, China's dual-credit policy, and the United States' EPA emissions standards collectively creating a powerful demand floor for EV batteries. Battery passport and carbon footprint disclosure requirements are adding new compliance dimensions that favor manufacturers with transparent and sustainable supply chains.

Supply Chain Trends

Supply chain localization has emerged as a defining strategic theme, driven by geopolitical considerations and incentive structures that reward domestic manufacturing. The buildout of regional supply chains in North America and Europe is reshaping global trade flows and creating opportunities for new entrants in cathode material processing, cell manufacturing, and recycling.

Critical mineral diversification efforts are accelerating, with significant investment flowing into lithium extraction from unconventional sources including direct lithium extraction from brines, geothermal brine processing, and clay-based deposits. These initiatives aim to reduce concentration risk and improve supply security for the industry.

Business Model Trends

Battery-as-a-service and subscription-based ownership models are gaining traction, particularly in commercial fleet applications where they reduce upfront capital requirements and align costs with utilization. Vehicle-to-grid services represent an emerging revenue opportunity that could fundamentally improve the economics of EV ownership by enabling battery owners to provide grid stabilization services and participate in energy markets."""
