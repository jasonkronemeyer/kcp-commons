from pathlib import Path

import pytest
from pyshacl import validate
from rdflib import Dataset, Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, RDF, RDFS
from rdflib.plugins.parsers.notation3 import BadSyntax

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "schemas" / "kcp-shapes.ttl"
VALID = ROOT / "examples" / "valid"
INVALID = ROOT / "examples" / "invalid"
NP = Namespace("http://www.nanopub.org/nschema#")
EX = Namespace("https://example.org/kcp/")
CITO = Namespace("http://purl.org/spar/cito/")
PROV = Namespace("http://www.w3.org/ns/prov#")

INVALID_REASONS = {
    "missing-assertion.trig": "exactly one assertion graph IRI",
    "missing-provenance.trig": "must attribute the assertion",
    "missing-context.trig": "contextual applicability and evidence status",
    "missing-rights.trig": "labeled rights and access-rights resource IRIs",
    "missing-lifecycle.trig": "review and lifecycle status",
    "wrong-graph.trig": "must attribute the assertion",
}


def load_dataset(path: Path) -> Dataset:
    dataset = Dataset(default_union=True)
    dataset.parse(path, format="trig")
    return dataset


def check(dataset: Dataset) -> tuple[bool, Graph, str]:
    conforms, report, text = validate(
        dataset,
        shacl_graph=str(SHAPES),
        shacl_graph_format="turtle",
        inference="none",
        advanced=False,
    )
    return conforms, report, text


@pytest.mark.parametrize("path", sorted(VALID.glob("*.trig")), ids=lambda p: p.name)
def test_valid_examples_conform(path: Path) -> None:
    conforms, _, text = check(load_dataset(path))
    assert conforms, text


@pytest.mark.parametrize("name,reason", INVALID_REASONS.items())
def test_invalid_examples_fail_for_documented_reason(name: str, reason: str) -> None:
    conforms, _, text = check(load_dataset(INVALID / name))
    assert not conforms
    assert reason in text


def test_every_invalid_example_has_an_expected_reason() -> None:
    assert {path.name for path in INVALID.glob("*.trig")} == set(INVALID_REASONS)


def test_empty_dataset_does_not_conform() -> None:
    conforms, _, text = check(Dataset(default_union=True))
    assert not conforms
    assert "exactly one nanopublication" in text


def test_multiple_nanopublications_do_not_conform() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.otherHead).add((EX.otherPacket, RDF.type, NP.Nanopublication))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "exactly one nanopublication" in text


def test_nanopublication_graph_roles_survive_trig_roundtrip() -> None:
    original = load_dataset(VALID / "conflicting.trig")
    serialized = original.serialize(format="trig")
    restored = Dataset(default_union=True)
    restored.parse(data=serialized, format="trig")

    assert set(original.quads((None, None, None, None))) == set(
        restored.quads((None, None, None, None))
    )
    assert (EX.packet, RDF.type, NP.Nanopublication) in restored.graph(EX.head)
    assert (EX.packet, NP.hasAssertion, EX.assertion) in restored.graph(EX.head)
    assert (EX.sample, EX.hasColor, EX.blue) in restored.graph(EX.assertion)
    assert (EX.assertion, CITO.disagreesWith, EX.sourceTwo) in restored.graph(
        EX.provenance
    )
    assert check(restored)[0]


def test_optional_evidence_links_can_be_absent() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    assert not list(dataset.triples((EX.assertion, CITO.citesAsEvidence, None)))
    assert not list(dataset.triples((EX.assertion, CITO.disagreesWith, None)))
    assert check(dataset)[0]


def test_conformance_and_citation_do_not_establish_truth() -> None:
    dataset = load_dataset(VALID / "false-claim.trig")
    assert (EX.twoPlusTwo, EX.equals, Literal(5)) in dataset.graph(EX.assertion)
    assert (EX.assertion, CITO.citesAsEvidence, EX.unverifiedSource) in dataset.graph(
        EX.provenance
    )
    assert check(dataset)[0]


def test_malformed_trig_is_rejected_by_parser() -> None:
    dataset = Dataset(default_union=True)
    with pytest.raises(BadSyntax):
        dataset.parse(data="<https://example.org/graph> { <broken>", format="trig")


def test_role_graphs_cannot_be_collapsed() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    head = dataset.graph(EX.head)
    head.set((EX.packet, NP.hasProvenance, EX.assertion))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "graph IRIs must be distinct" in text


def test_head_triples_must_be_in_a_named_graph() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    head = dataset.graph(EX.head)
    triples = list(head.triples((None, None, None)))
    head.remove((None, None, None))
    for triple in triples:
        dataset.add(triple)
    conforms, _, text = check(dataset)
    assert not conforms
    assert "together in a distinct named head graph" in text


@pytest.mark.parametrize(
    "graph,reason",
    [
        (EX.head, "exactly one nanopublication"),
        (EX.assertion, "assertion graph must contain a triple"),
        (EX.provenance, "must attribute the assertion"),
        (EX.publication, "labeled rights and access-rights resource IRIs"),
    ],
)
def test_required_named_graphs_cannot_be_missing(graph: URIRef, reason: str) -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(graph).remove((None, None, None))
    conforms, _, text = check(dataset)
    assert not conforms
    assert reason in text


@pytest.mark.parametrize(
    "relation,reason",
    [
        (NP.hasAssertion, "assertion graph must contain a triple"),
        (NP.hasProvenance, "must attribute the assertion"),
        (NP.hasPublicationInfo, "labeled rights and access-rights resource IRIs"),
    ],
)
def test_graph_references_must_point_to_the_correct_content(
    relation: URIRef, reason: str
) -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.head).set((EX.packet, relation, EX.nonexistentGraph))
    conforms, _, text = check(dataset)
    assert not conforms
    assert reason in text


@pytest.mark.parametrize(
    "relation,reason",
    [
        (NP.hasAssertion, "exactly one assertion graph IRI"),
        (NP.hasProvenance, "exactly one provenance graph IRI"),
        (NP.hasPublicationInfo, "exactly one publication-info graph IRI"),
    ],
)
def test_graph_references_cannot_be_literals(relation: URIRef, reason: str) -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.head).set((EX.packet, relation, Literal("not a graph IRI")))
    conforms, _, text = check(dataset)
    assert not conforms
    assert reason in text


def test_head_relationships_cannot_be_split_across_graphs() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    triple = (EX.packet, NP.hasProvenance, EX.provenance)
    dataset.graph(EX.head).remove(triple)
    dataset.graph(EX.publication).add(triple)
    conforms, _, text = check(dataset)
    assert not conforms
    assert "together in a distinct named head graph" in text


def test_assertion_moved_to_provenance_graph_does_not_conform() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    assertion = dataset.graph(EX.assertion)
    for triple in list(assertion):
        assertion.remove(triple)
        dataset.graph(EX.provenance).add(triple)
    conforms, _, text = check(dataset)
    assert not conforms
    assert "assertion graph must contain a triple" in text


def test_assertion_triple_presence_does_not_establish_a_meaningful_claim() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    assertion = dataset.graph(EX.assertion)
    assertion.remove((None, None, None))
    assertion.add((EX.assertion, PROV.wasAttributedTo, EX.syntheticAgent))
    assert check(dataset)[0]


def test_provenance_moved_to_assertion_graph_does_not_conform() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    provenance = dataset.graph(EX.provenance)
    for triple in list(provenance):
        provenance.remove(triple)
        dataset.graph(EX.assertion).add(triple)
    conforms, _, text = check(dataset)
    assert not conforms
    assert "must attribute the assertion" in text


def test_flattening_during_serialization_loses_required_graph_identity() -> None:
    original = load_dataset(VALID / "minimal.trig")
    flattened = Graph()
    for triple in original.triples((None, None, None)):
        flattened.add(triple)
    restored = Dataset(default_union=True)
    restored.parse(data=flattened.serialize(format="turtle"), format="turtle")

    assert set(original.triples((None, None, None))) == set(
        restored.triples((None, None, None))
    )
    assert set(original.quads((None, None, None, None))) != set(
        restored.quads((None, None, None, None))
    )
    conforms, _, text = check(restored)
    assert not conforms
    assert "together in a distinct named head graph" in text


def test_assertion_graph_cannot_be_empty() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.assertion).remove((None, None, None))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "assertion graph must contain a triple" in text


def test_evidence_status_is_required_even_without_evidence() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.provenance).remove((EX.assertion, DCTERMS.description, None))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "contextual applicability and evidence status" in text


def test_evidence_references_must_be_iris() -> None:
    dataset = load_dataset(VALID / "supporting.trig")
    provenance = dataset.graph(EX.provenance)
    provenance.set((EX.assertion, CITO.citesAsEvidence, Literal("not an IRI")))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "Evidence links in the provenance graph must reference IRIs" in text


def test_rights_reference_requires_a_label_in_publication_info() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.publication).remove((EX.rightsUndetermined, RDFS.label, None))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "labeled rights and access-rights resource IRIs" in text


def test_additional_rights_references_must_also_be_labeled() -> None:
    dataset = load_dataset(VALID / "minimal.trig")
    dataset.graph(EX.publication).add((EX.packet, DCTERMS.rights, EX.unlabeledRights))
    conforms, _, text = check(dataset)
    assert not conforms
    assert "Every rights and access-rights value" in text


def test_restricted_evidence_can_remain_a_reference() -> None:
    dataset = load_dataset(VALID / "restricted.trig")
    assert (EX.assertion, CITO.citesAsEvidence, EX.restrictedSource) in dataset.graph(
        EX.provenance
    )
    assert check(dataset)[0]
