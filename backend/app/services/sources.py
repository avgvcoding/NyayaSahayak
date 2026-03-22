from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class SourceSeed:
    slug: str
    title: str
    url: str
    source_type: str = "html"
    tags: list[str] = field(default_factory=list)


DEFAULT_LEGAL_SOURCES: list[SourceSeed] = [
    SourceSeed(
        slug="constitution_of_india",
        title="Constitution of India",
        url="https://www.indiacode.nic.in/bitstream/123456789/16124/1/the_constitution_of_india.pdf",
        source_type="pdf",
        tags=["constitution", "fundamental-rights", "citizenship"],
    ),
    SourceSeed(
        slug="ipc_1860_legacy_reference",
        title="Indian Penal Code, 1860 (legacy reference)",
        url="https://www.indiacode.nic.in/handle/123456789/4219?view_type=browse",
        tags=["criminal-law", "legacy"],
    ),
    SourceSeed(
        slug="bharatiya_nyaya_sanhita_2023",
        title="Bharatiya Nyaya Sanhita, 2023",
        url="https://www.indiacode.nic.in/bitstream/123456789/20062/1/a202345.pdf",
        source_type="pdf",
        tags=["criminal-law", "bns"],
    ),
    SourceSeed(
        slug="bharatiya_nagarik_suraksha_sanhita_2023",
        title="Bharatiya Nagarik Suraksha Sanhita, 2023",
        url="https://www.indiacode.nic.in/bitstream/123456789/20099/1/eng.pdf",
        source_type="pdf",
        tags=["criminal-procedure", "fir", "bail", "bnss"],
    ),
    SourceSeed(
        slug="information_technology_act_2000",
        title="Information Technology Act, 2000",
        url="https://www.indiacode.nic.in/handle/123456789/1999",
        tags=["cyber-law", "it-act"],
    ),
    SourceSeed(
        slug="industrial_relations_code_2020",
        title="Industrial Relations Code, 2020",
        url="https://www.indiacode.nic.in/handle/123456789/22040?locale=en",
        tags=["employment-law", "wages", "termination"],
    ),
    SourceSeed(
        slug="special_marriage_act_search",
        title="Special Marriage Act, 1954",
        url=(
            "https://www.indiacode.nic.in/handle/123456789/1360/simple-search?"
            "filtername=title&filterquery=Special+Marriage+Act%2C+1954&filtertype=equals"
        ),
        tags=["family-law", "marriage"],
    ),
    SourceSeed(
        slug="family_courts_act_search",
        title="Family Courts Act, 1984",
        url=(
            "https://www.indiacode.nic.in/handle/123456789/1360/simple-search?"
            "filtername=title&filterquery=Family+Courts+Act%2C+1984&filtertype=equals"
        ),
        tags=["family-law", "divorce", "custody"],
    ),
    SourceSeed(
        slug="domestic_violence_act_2005",
        title="Protection of Women from Domestic Violence Act, 2005",
        url="https://www.indiacode.nic.in/handle/123456789/18241",
        tags=["family-law", "women-rights", "protection-orders"],
    ),
    SourceSeed(
        slug="tele_law_programme",
        title="Tele-Law Programme",
        url="https://doj.gov.in/tele-law-2/",
        tags=["legal-aid", "government-schemes"],
    ),
    SourceSeed(
        slug="nalsa_beneficiaries_report",
        title="NALSA Legal Service Beneficiaries Report",
        url="https://nalsa.gov.in/legal-service-beneficiaries-report/",
        tags=["legal-aid", "nalsa"],
    ),
    SourceSeed(
        slug="consumer_affairs_faqs",
        title="Department of Consumer Affairs FAQs",
        url="https://consumeraffairs.nic.in/latest-updates",
        tags=["consumer-rights", "complaints"],
    ),
    SourceSeed(
        slug="consumer_app_knowledge_base",
        title="National Consumer Helpline Consumer App",
        url="https://consumerhelpline.gov.in/apps/consumerapp/",
        tags=["consumer-rights", "complaints", "faq"],
    ),
    SourceSeed(
        slug="national_cybercrime_reporting_portal",
        title="National Cyber Crime Reporting Portal",
        url="https://www.cybercrime.gov.in/",
        tags=["cyber-law", "complaints", "police-procedure"],
    ),
]
