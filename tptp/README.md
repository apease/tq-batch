# SUMO test questions as TPTP problems

```
      DIR/Problems/SOURCE/NAME<f>1.p   the whole knowledge base, by include()s of
                                       shared axiom files, plus the TQ's own
                                       assertions and its conjecture
      DIR/Problems/SOURCE/NAME<f>2.p   self-contained: the axioms Sigma-rs's SInE
                                       selected, as provers are given them
      DIR/Axioms/STEM<f>N.ax           one file per ontology file (STEM), one for
                                       the axioms Sigma-rs derives itself
                                       (SUMO_derived) and, for tff/thf, one of type
                                       declarations (SUMO_types); N is a version,
                                       a new one only when the content differs

    <f> is TPTP's form character: + fof, _ tff, ^ thf.  An axiom file is reused by
    every problem whose formulas from that file it contains, so problems share
    them as TPTP problems share Axioms/CSR002+0.ax.
```

Set `$TPTP` to this directory so `include('Axioms/...')` resolves.
