"""UPT-25: research closure and evidence-level audit.

This machine-readable audit distinguishes verified mathematical structures
from unresolved requirements for a physical theory. It deliberately does
not label the framework empirically validated.
"""
MILESTONES = (
    {
        "id": "UPT-17",
        "claim": "Finite-dimensional reversible/dissipative compatibility",
        "status": "verified_algebraically",
        "evidence": "unit-tested finite-dimensional GENERIC identities",
        "limitation": "operators and degeneracy conditions were declared inputs",
    },
    {
        "id": "UPT-18",
        "claim": "Graph-constructed projected operators",
        "status": "verified_as_construction",
        "evidence": "finite cycle graph symmetry, positivity, and degeneracy checks",
        "limitation": "projection conditions were imposed, not derived microscopically",
    },
    {
        "id": "UPT-19",
        "claim": "Graph-size and topology behavior",
        "status": "verified_for_tested_graphs",
        "evidence": "paths, cycles, complete graphs, and cycle spectral scaling probes",
        "limitation": "finite samples do not establish a universal graph limit",
    },
    {
        "id": "UPT-20",
        "claim": "Dissipative mobility from constrained Onsager minimization",
        "status": "conditionally_derived",
        "evidence": "KKT derivation and residual tests",
        "limitation": "quadratic dissipation metric and energy constraint are model inputs",
    },
    {
        "id": "UPT-21",
        "claim": "Nonlinear three-dimensional rank-two Poisson bracket",
        "status": "verified_for_special_case",
        "evidence": "analytic Jacobiator and Casimir tests",
        "limitation": "special rank-two structure, not a general higher-dimensional result",
    },
    {
        "id": "UPT-22",
        "claim": "Generic state-dependent scalar modulation",
        "status": "falsified_as_general_rule",
        "evidence": "Jacobi stress test fails on higher-rank cycle brackets",
        "limitation": "failure applies to the tested generic scalar-multiplier ansatz",
    },
    {
        "id": "UPT-23",
        "claim": "Casimir-dependent nonlinear cycle bracket",
        "status": "verified_for_constructed_family",
        "evidence": "Jacobi, Casimir, energy, and entropy checks over tested sizes",
        "limitation": "sufficient family; not uniquely derived from microphysics",
    },
    {
        "id": "UPT-24",
        "claim": "Periodic graph differential-operator refinement",
        "status": "verified_for_test_mode",
        "evidence": "second-order centered-difference convergence on a Fourier mode",
        "limitation": "not convergence of the full nonlinear coupled evolution",
    },
)

UNRESOLVED_PHYSICAL_REQUIREMENTS = (
    "microscopic ontology and derivation of state variables",
    "physical units and operational definitions of energy and entropy",
    "derivation or measurement of the dissipation metric and graph topology",
    "general state-dependent Poisson structure for the intended physical state space",
    "full continuum limit for coupled reversible and dissipative solutions",
    "causal Lorentz-covariant and gravitational completion",
    "well-posed initial-value problem and stability analysis",
    "distinct quantitative observable separating UPT from established baselines",
    "parameter estimation and out-of-sample comparison with observational data",
)

def completion_audit():
    """Return evidence summary and explicit stopping decision."""
    return {
        "milestones": MILESTONES,
        "verified_mathematical_milestones": sum(
            item["status"] in (
                "verified_algebraically", "verified_as_construction",
                "verified_for_tested_graphs", "conditionally_derived",
                "verified_for_special_case", "verified_for_constructed_family",
                "verified_for_test_mode",
            ) for item in MILESTONES
        ),
        "negative_results": tuple(
            item["id"] for item in MILESTONES
            if item["status"] == "falsified_as_general_rule"
        ),
        "unresolved_physical_requirements": UNRESOLVED_PHYSICAL_REQUIREMENTS,
        "empirically_validated": False,
        "physical_theory_complete": False,
        "decision": "mathematical_phase_complete; physical_validation_blocked",
    }
