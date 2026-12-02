# LET ME OUT! – FINAL D HEALTH – REPRODUCERBARA BEVIS

Datum2026-12-02. Ingen produktionskodändring. Exakt source ee14c4f8ab990ed1c482752107bc20906b572ddc, archive465c90687fc444e1b0c9c481a25d906c787fe9a0, ROM SHA256 dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd. Render-Aware AI ingår inte.

## Användning och bevisgräns

Denna bilaga är en läsbar kopia av de nya testvektorerna, observerade råresultaten, körbar testkod och exakta workflow-recept. Råa debuggertransaktioner, native binärer/listningar och bilder finns i det permanent frysta GitHub-paketet. De långa stressråloggarna finns i identifierade Actions-artefakter, med respektive verifierad ZIP-hash nedan.

Rapport: https://docs.google.com/document/d/1LanX-VxxOp8dtJO-1ecndw-MPquEmujyo3n8h6K7g3E/edit
Auditgren: https://github.com/Odourman/let-me-out/tree/audit/health-final-d-20261202/health-final-d-audit
Paket: https://github.com/Odourman/let-me-out/raw/refs/heads/audit/health-final-d-20261202/health-final-d-audit/HEALTH_FINAL_D_NATIVE_EVIDENCE.zip
Paketstorlek 1347810 byte; SHA256 d61578e3823e3fe51b99710e797ba71dea71198924f19b4b90f0a913b3d3b716.

Placera native_events.py/cpu_domains.py/axes.py/deadline.py/evidence.py i health-final-d-audit under repo-roten. Bygg D i en separat kopia av källcommitten med --event-priority enligt rapporten; utan flaggan ska C-hashen matcha. Gopher2600 v0.57.2 ska finnas på /workspace/.g5ar-env01/bin/gopher2600. CPU-proven använder py65==1.2.0 i /tmp/health-py65. Workflow-recepten nedan installerar verktygen och verifierar Gopher- och ROM-hashar.

För riktade D-prov: python3 health-final-d-audit/native_events.py /path/to/build1/let-me-out.bin /tmp/new-events-D
För C-negativ kontroll: HEALTH_C_NEGATIVE=1 HEALTH_EXPECT_HASH=90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3 python3 health-final-d-audit/native_events.py /path/to/C/let-me-out.bin /tmp/new-events-C
För CPU: python3 health-final-d-audit/cpu_domains.py /path/to/build1/let-me-out.bin
För diagonaler: python3 health-final-d-audit/axes.py /path/to/build1/let-me-out.bin
För tidigare deadline: python3 health-final-d-audit/deadline.py /path/to/build1/let-me-out.bin

C-negativ kontroll avslutas framgångsrikt när det gamla felet reproducerats; det betyder inte produkt-PASS. Hela native eventmatrisen använder initial RAM-injektion och riktiga följande input-/CPU-händelser. E1-kantfallen har de nåbarhetsbegränsningar som dokumenteras per fall och i rapporten.

## Sammanfattning och råa bevisrader

Fältordning för case.actual är [score,lives,key,RoomDone,Unlocked,CapStart,Best0,Best1,Best2,F6]. expected är de första fyra. Fixture-adresser anges i hex och värden i decimal. stack_low.depth anger faktiskt observerade byte; minimum anger SP efter push. debugger-TX/RX och snapshots finns i ZIP.

{
  "runs": [
    46963774446,
    46964232913,
    46931244084,
    46932523760
  ],
  "artifacts": [
    {
      "run": 46963774446,
      "id": 15651835726,
      "name": "HEALTH-FINAL-D-STRESS-911",
      "size": 1742071,
      "sha256": "534831085d395c59897828380c8ebdcb3b6c7bdd0f0202b4dc969ab0111eaada"
    },
    {
      "run": 46963774446,
      "id": 15651620951,
      "name": "HEALTH-FINAL-D-STRESS-101",
      "size": 1721895,
      "sha256": "5d433e244786567e7a6be31aa2f02c6315cbbe39accc7a87719fa8331f37f4a6"
    },
    {
      "run": 46963774446,
      "id": 15651010411,
      "name": "HEALTH-FINAL-D-INDEPENDENT-NATIVE",
      "size": 1375646,
      "sha256": "17019fdecfd16e8b3c0c003d6076833bdac1d75f87c3c87bf060e3cc54c5e925"
    },
    {
      "run": 46963774446,
      "id": 15650975658,
      "name": "HEALTH-FINAL-D-STRESS-1223",
      "size": 1592887,
      "sha256": "b78a2ffbd54775918d7e241be6d719e2fd80cbb55583650b96b875a42ec91557"
    },
    {
      "run": 46963774446,
      "id": 15650545955,
      "name": "HEALTH-FINAL-D-STRESS-313",
      "size": 1592395,
      "sha256": "31d91cdb1c20ed9b6252e89a4b55f614b8cd4545578a5b234958fcfa74b9bef4"
    },
    {
      "run": 46964232913,
      "id": 15651005608,
      "name": "HEALTH-FINAL-D-AXES",
      "size": 164997,
      "sha256": "4887a3765021c72c96123af2af7285b66eaed0e3ec31c19082a72c937a66c16d"
    },
    {
      "run": 46964232913,
      "id": 15650307360,
      "name": "HEALTH-FINAL-D-STELLA",
      "size": 141398,
      "sha256": "3a166afe1eaa6bc80cec94d1f4ca4ff3e446731b9c1270bec52747a84a9611b2"
    },
    {
      "run": 46931244084,
      "id": 15634692228,
      "name": "final-d-natural-173",
      "size": 2634492,
      "sha256": "4c22e92f024cce0eb7e887ca355642f02867eb6d209ab0a9bfbe57bbc9103b3b"
    },
    {
      "run": 46931244084,
      "id": 15634363427,
      "name": "final-d-stress-101",
      "size": 1593795,
      "sha256": "cb3b7318b5fa986326b4217c2d3760fdef4a4d147c8692df9495fb49cab04eef"
    },
    {
      "run": 46931244084,
      "id": 15634333270,
      "name": "final-d-stress-29",
      "size": 1595334,
      "sha256": "180c49b9162710c2fc71fe7f09aea114e84e8d5f0e30f24d652dc6b8691a245e"
    },
    {
      "run": 46931244084,
      "id": 15634327884,
      "name": "final-d-natural-89",
      "size": 1169252,
      "sha256": "ab6f7ea324911cdfae2106e2b6f2332931d7bf2bacf2e4cc8e9e69bbca66b948"
    },
    {
      "run": 46931244084,
      "id": 15634148598,
      "name": "final-d-stress-911",
      "size": 1734828,
      "sha256": "47b6246c8d2ef03d291d6a3d07ad8f9b2b3fed3aec42fa6f166e88ecfac5ac29"
    },
    {
      "run": 46931244084,
      "id": 15634082981,
      "name": "final-d-stress-17",
      "size": 1823497,
      "sha256": "a6f89b38fc026b014093818c092b1c490a16993c48333f8ef3ee57b1e4e8b578"
    },
    {
      "run": 46931244084,
      "id": 15633998229,
      "name": "final-d-stress-2026",
      "size": 1809552,
      "sha256": "3d29dc6d0ebaecf84f0e6c15c73b2506f09bc966f28e15e1490770b6a2be8b9f"
    },
    {
      "run": 46931244084,
      "id": 15633918450,
      "name": "final-d-natural-211",
      "size": 7626983,
      "sha256": "3cbf767b0076da8296e62994ec5b42f258931ed08e9d52be14bd40e2413735ab"
    },
    {
      "run": 46931244084,
      "id": 15633678060,
      "name": "final-d-natural-24",
      "size": 1623814,
      "sha256": "fc881feaebbb249087688713e85b05cdf8c2921149550651a87dcabb2444533a"
    },
    {
      "run": 46931244084,
      "id": 15633657975,
      "name": "final-d-native-source-build",
      "size": 386879,
      "sha256": "40cc84a4e5bb266f5e2d06e6ebfccfcadf87860ebd435853071ffeefc340069e"
    },
    {
      "run": 46931244084,
      "id": 15633438774,
      "name": "final-d-stress-701",
      "size": 1726128,
      "sha256": "23bbc884885ef9d3cc2dec9279e275b0f3b0823008e2cafed33d4ea9289f0d95"
    },
    {
      "run": 46931244084,
      "id": 15633343784,
      "name": "final-d-stress-313",
      "size": 1719488,
      "sha256": "5ceaad8eee33672357fa71ac64546e2e3498d47a90ac24d73beb10a2dc5b37d3"
    },
    {
      "run": 46931244084,
      "id": 15633063466,
      "name": "final-d-stress-404",
      "size": 1592910,
      "sha256": "08410a666c527f5642c79094bc2d4396a259323880d3e7d35fe9f03b4936d6fd"
    },
    {
      "run": 46931244084,
      "id": 15633063192,
      "name": "final-d-natural-127",
      "size": 2451747,
      "sha256": "6ac0b8dc44b9a9fdd494de9f1b3d8fa5069c45c5e92f0ed2c360b4d3eba93a11"
    },
    {
      "run": 46931244084,
      "id": 15632923930,
      "name": "final-d-stress-403",
      "size": 1592425,
      "sha256": "1cf4e43efb4abb2a40d9a55d7d5d505e2147b24f1ac38057d930c0cd80d0e8e1"
    },
    {
      "run": 46931244084,
      "id": 15632738863,
      "name": "final-d-stress-1223",
      "size": 1594496,
      "sha256": "0a4e956a1a9a3144c5c66b2e78ae0e8ec36b6710eba13c06ed270b90999971fb"
    },
    {
      "run": 46931244084,
      "id": 15631739162,
      "name": "final-d-natural-53",
      "size": 1744994,
      "sha256": "44f598e93eefa4fc8051d3f45e1628b96992409edd20cbc396f32bba14842ee3"
    },
    {
      "run": 46932523760,
      "id": 15634379590,
      "name": "final-d-stock-stella",
      "size": 141689,
      "sha256": "1648afd3cb813e91cd0d4ca15ccdb83c355b8f559e5de25ec5efd0d47af46de3"
    }
  ],
  "own_stress": [
    {
      "event": "stress_summary",
      "unix_ns": 1796243583024420600,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9656,
      "resets": 5,
      "artifact": "HEALTH-FINAL-D-STRESS-911"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796243573692164000,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9660,
      "resets": 5,
      "artifact": "HEALTH-FINAL-D-STRESS-101"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796243556702573600,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9755,
      "resets": 5,
      "artifact": "HEALTH-FINAL-D-STRESS-1223"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796243538501886000,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9818,
      "resets": 5,
      "artifact": "HEALTH-FINAL-D-STRESS-313"
    }
  ],
  "developer_stress": [
    {
      "event": "stress_summary",
      "unix_ns": 1796231344900796400,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9660,
      "resets": 5,
      "artifact": "final-d-stress-101"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231268112309800,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9827,
      "resets": 5,
      "artifact": "final-d-stress-29"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231305040999200,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9656,
      "resets": 5,
      "artifact": "final-d-stress-911"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231257637282000,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9753,
      "resets": 5,
      "artifact": "final-d-stress-17"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231248273565700,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9679,
      "resets": 5,
      "artifact": "final-d-stress-2026"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231304405536500,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9770,
      "resets": 5,
      "artifact": "final-d-stress-701"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231292003711500,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9818,
      "resets": 5,
      "artifact": "final-d-stress-313"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231273620853800,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9751,
      "resets": 5,
      "artifact": "final-d-stress-404"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231317182689000,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9651,
      "resets": 5,
      "artifact": "final-d-stress-403"
    },
    {
      "event": "stress_summary",
      "unix_ns": 1796231310094251300,
      "completed": 10000,
      "intended": 10000,
      "hist": {
        "262": 9977
      },
      "bad": [],
      "active": 9755,
      "resets": 5,
      "artifact": "final-d-stress-1223"
    }
  ],
  "developer_natural": [
    {
      "event": "finish",
      "unix_ns": 1796231167555399700,
      "frames": 3578,
      "active": 3382,
      "exits": 7,
      "deaths": 3,
      "score": 95,
      "lives": 0,
      "scanlines": {
        "40": 1,
        "262": 3577
      },
      "artifact": "final-d-natural-173"
    },
    {
      "event": "finish",
      "unix_ns": 1796231201786875000,
      "frames": 1860,
      "active": 1751,
      "exits": 4,
      "deaths": 3,
      "score": 150,
      "lives": 0,
      "scanlines": {
        "40": 1,
        "262": 1859
      },
      "artifact": "final-d-natural-89"
    },
    {
      "event": "finish",
      "unix_ns": 1796231307796739000,
      "frames": 11003,
      "active": 10787,
      "exits": 4,
      "deaths": 1,
      "score": 50,
      "lives": 2,
      "scanlines": {
        "40": 1,
        "262": 11002
      },
      "artifact": "final-d-natural-211"
    },
    {
      "event": "finish",
      "unix_ns": 1796231169036711700,
      "frames": 2677,
      "active": 2632,
      "exits": 5,
      "deaths": 3,
      "score": 145,
      "lives": 0,
      "scanlines": {
        "40": 1,
        "262": 2676
      },
      "artifact": "final-d-natural-24"
    },
    {
      "event": "finish",
      "unix_ns": 1796231144261353500,
      "frames": 3491,
      "active": 3340,
      "exits": 8,
      "deaths": 2,
      "score": 380,
      "lives": 0,
      "scanlines": {
        "40": 1,
        "262": 3490
      },
      "artifact": "final-d-natural-127"
    },
    {
      "event": "finish",
      "unix_ns": 1796231221988464600,
      "frames": 2879,
      "active": 2805,
      "exits": 5,
      "deaths": 3,
      "score": 270,
      "lives": 0,
      "scanlines": {
        "40": 1,
        "262": 2878
      },
      "artifact": "final-d-natural-53"
    }
  ],
  "bank_changed_bytes": [
    0,
    0,
    1050,
    0
  ],
  "events_D": {
    "negative_control": false,
    "cases": [
      {
        "case": "fresh-key-K1",
        "actual": [
          0,
          1,
          1,
          0,
          0,
          0,
          0,
          0,
          0,
          2
        ],
        "expected": [
          0,
          1,
          1,
          0
        ],
        "depth": 4
      },
      {
        "case": "fatal-arrival-0-1",
        "actual": [
          0,
          0,
          1,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          0,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "fatal-arrival-0-2",
        "actual": [
          0,
          1,
          1,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          1,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "fatal-arrival-0-3",
        "actual": [
          0,
          2,
          1,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "fatal-arrival-450-1",
        "actual": [
          450,
          0,
          1,
          2,
          0,
          0,
          80,
          4,
          0,
          0
        ],
        "expected": [
          450,
          0,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "fatal-arrival-450-2",
        "actual": [
          450,
          1,
          1,
          2,
          0,
          0,
          80,
          4,
          0,
          0
        ],
        "expected": [
          450,
          1,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "fatal-arrival-450-3",
        "actual": [
          450,
          2,
          1,
          2,
          0,
          0,
          80,
          4,
          0,
          0
        ],
        "expected": [
          450,
          2,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "ordinary-pickup",
        "actual": [
          50,
          1,
          2,
          0,
          0,
          0,
          80,
          0,
          0,
          2
        ],
        "expected": [
          50,
          1,
          2,
          0
        ],
        "depth": 7
      },
      {
        "case": "fresh-key-and-death",
        "actual": [
          0,
          0,
          1,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          0,
          1,
          2
        ],
        "depth": 6
      },
      {
        "case": "exit-normal-0",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-lethal-0",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "exit-killed-contact-0",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-kill-other-hunter-0",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "unlock-lethal-0",
        "actual": [
          0,
          2,
          2,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 4
      },
      {
        "case": "unlock-normal-0",
        "actual": [
          0,
          3,
          2,
          0,
          1,
          0,
          0,
          0,
          0,
          2
        ],
        "expected": [
          0,
          3,
          2,
          0
        ],
        "depth": 4
      },
      {
        "case": "exit-normal-1",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-lethal-1",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "exit-killed-contact-1",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-kill-other-hunter-1",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "unlock-lethal-1",
        "actual": [
          0,
          2,
          2,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 4
      },
      {
        "case": "unlock-normal-1",
        "actual": [
          0,
          3,
          2,
          0,
          1,
          0,
          0,
          0,
          0,
          2
        ],
        "expected": [
          0,
          3,
          2,
          0
        ],
        "depth": 4
      },
      {
        "case": "exit-normal-2",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-lethal-2",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "exit-killed-contact-2",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-kill-other-hunter-2",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "unlock-lethal-2",
        "actual": [
          0,
          2,
          2,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 4
      },
      {
        "case": "unlock-normal-2",
        "actual": [
          0,
          3,
          2,
          0,
          1,
          0,
          0,
          0,
          0,
          2
        ],
        "expected": [
          0,
          3,
          2,
          0
        ],
        "depth": 4
      },
      {
        "case": "exit-normal-3",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-lethal-3",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "exit-killed-contact-3",
        "actual": [
          100,
          3,
          2,
          1,
          1,
          0,
          0,
          1,
          0,
          0
        ],
        "expected": [
          100,
          3,
          2,
          1
        ],
        "depth": 6
      },
      {
        "case": "exit-kill-other-hunter-3",
        "actual": [
          0,
          2,
          2,
          2,
          1,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 6
      },
      {
        "case": "unlock-lethal-3",
        "actual": [
          0,
          2,
          2,
          2,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          2,
          2
        ],
        "depth": 4
      },
      {
        "case": "unlock-normal-3",
        "actual": [
          0,
          3,
          2,
          0,
          1,
          0,
          0,
          0,
          0,
          2
        ],
        "expected": [
          0,
          3,
          2,
          0
        ],
        "depth": 4
      },
      {
        "case": "exit175",
        "actual": [
          175,
          3,
          2,
          1,
          1,
          0,
          117,
          1,
          0,
          0
        ],
        "expected": [
          175,
          3,
          2,
          1
        ],
        "depth": 6
      }
    ],
    "max_observed_stack": 7
  },
  "events_C": {
    "negative_control": true,
    "cases": [
      {
        "case": "fresh-key-K1",
        "actual": [
          50,
          1,
          2,
          0,
          0,
          0,
          80,
          0,
          0,
          2
        ],
        "expected": [
          0,
          1,
          1,
          0
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-0-1",
        "actual": [
          50,
          0,
          2,
          2,
          0,
          0,
          80,
          0,
          0,
          0
        ],
        "expected": [
          0,
          0,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-0-2",
        "actual": [
          50,
          1,
          2,
          2,
          0,
          0,
          80,
          0,
          0,
          0
        ],
        "expected": [
          0,
          1,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-0-3",
        "actual": [
          50,
          2,
          2,
          2,
          0,
          0,
          80,
          0,
          0,
          0
        ],
        "expected": [
          0,
          2,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-450-1",
        "actual": [
          500,
          1,
          2,
          2,
          0,
          0,
          0,
          5,
          0,
          0
        ],
        "expected": [
          450,
          0,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-450-2",
        "actual": [
          500,
          2,
          2,
          2,
          0,
          0,
          0,
          5,
          0,
          0
        ],
        "expected": [
          450,
          1,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "fatal-arrival-450-3",
        "actual": [
          500,
          3,
          2,
          2,
          0,
          0,
          0,
          5,
          0,
          0
        ],
        "expected": [
          450,
          2,
          1,
          2
        ],
        "depth": 7
      },
      {
        "case": "exit175",
        "actual": [
          175,
          3,
          2,
          1,
          1,
          0,
          117,
          1,
          0,
          0
        ],
        "expected": [
          175,
          3,
          2,
          1
        ],
        "depth": 9
      }
    ],
    "max_observed_stack": 9
  },
  "cpu_domains": [
    {
      "test": "actual6502_RNG",
      "cycle": 65535,
      "accepted": 61440,
      "joint": 5120,
      "multiplicity": 12,
      "max_choose_cycles": 154,
      "worst_start": 34983
    },
    {
      "test": "actual6502_overlap",
      "pairs": 65536,
      "inline_equivalent": true
    },
    {
      "test": "actual6502_score",
      "cases": 33
    },
    {
      "test": "endless_progression",
      "cases": 96,
      "death_does_not_increment": true,
      "no_immediate_repeat": true,
      "cap": 11
    },
    {
      "test": "extra_life",
      "thresholds": 66,
      "recrosses": 66,
      "max_earned_lives": 69
    }
  ],
  "raw_case_rows": [
    {
      "event": "stack_low",
      "unix_ns": 1796243387295335000,
      "case": "fresh-key-K1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=009 CL=142\n",
      "timer": "INTIM=0x25 remn=0x0d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243387308808200,
      "case": "fresh-key-K1",
      "before": [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        2
      ],
      "expected": [
        0,
        1,
        1,
        0
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 1,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 0,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 1,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 12,
        "0x96": 82
      }
    },
    {
      "event": "followup",
      "unix_ns": 1796243387346035000,
      "case": "fresh-key-K1",
      "later": [
        50,
        1,
        2,
        0,
        0,
        0,
        80,
        0,
        0,
        3
      ],
      "twice": [
        50,
        1,
        2,
        0,
        0,
        0,
        80,
        0,
        0,
        4
      ]
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243388834694700,
      "case": "fatal-arrival-0-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243388846296300,
      "case": "fatal-arrival-0-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243388848747800,
      "case": "fatal-arrival-0-1",
      "before": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        0,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 1,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243390347899100,
      "case": "fatal-arrival-0-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243390359527000,
      "case": "fatal-arrival-0-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243390361878800,
      "case": "fatal-arrival-0-2",
      "before": [
        0,
        2,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        1,
        1,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        1,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 2,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243391858481200,
      "case": "fatal-arrival-0-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243391870099200,
      "case": "fatal-arrival-0-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243391872330200,
      "case": "fatal-arrival-0-3",
      "before": [
        0,
        3,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        1,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243393372494000,
      "case": "fatal-arrival-450-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243393384195600,
      "case": "fatal-arrival-450-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243393386432000,
      "case": "fatal-arrival-450-1",
      "before": [
        450,
        1,
        1,
        0,
        0,
        0,
        80,
        4,
        0,
        1
      ],
      "actual": [
        450,
        0,
        1,
        2,
        0,
        0,
        80,
        4,
        0,
        0
      ],
      "expected": [
        450,
        0,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 1,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 194,
        "0xab": 1,
        "0xe0": 80,
        "0xe1": 4,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 80,
        "0xcf": 4,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243394874315000,
      "case": "fatal-arrival-450-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243394885831200,
      "case": "fatal-arrival-450-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243394888278500,
      "case": "fatal-arrival-450-2",
      "before": [
        450,
        2,
        1,
        0,
        0,
        0,
        80,
        4,
        0,
        1
      ],
      "actual": [
        450,
        1,
        1,
        2,
        0,
        0,
        80,
        4,
        0,
        0
      ],
      "expected": [
        450,
        1,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 2,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 194,
        "0xab": 1,
        "0xe0": 80,
        "0xe1": 4,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 80,
        "0xcf": 4,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243396377864200,
      "case": "fatal-arrival-450-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=121\n",
      "timer": "INTIM=0x24 remn=0x08 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243396389593600,
      "case": "fatal-arrival-450-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243396392162000,
      "case": "fatal-arrival-450-3",
      "before": [
        450,
        3,
        1,
        0,
        0,
        0,
        80,
        4,
        0,
        1
      ],
      "actual": [
        450,
        2,
        1,
        2,
        0,
        0,
        80,
        4,
        0,
        0
      ],
      "expected": [
        450,
        2,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "valid nonoverlapping initial player/NPC; joystick creates contact",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 194,
        "0xab": 1,
        "0xe0": 80,
        "0xe1": 4,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 80,
        "0xcf": 4,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 20,
        "0x96": 82,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243397879897300,
      "case": "ordinary-pickup",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=007\n",
      "timer": "INTIM=0x24 remn=0x2e intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243397891429400,
      "case": "ordinary-pickup",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=-50\n",
      "timer": "INTIM=0x1f remn=0x0c intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243397892236800,
      "case": "ordinary-pickup",
      "minimum": 248,
      "depth": 7,
      "cpu": "PC=f96e A=32 X=01 Y=08 SP=f8 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=236 CL=088\n",
      "timer": "INTIM=0x19 remn=0x2e intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243397894525200,
      "case": "ordinary-pickup",
      "before": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        50,
        1,
        2,
        0,
        0,
        0,
        80,
        0,
        0,
        2
      ],
      "expected": [
        50,
        1,
        2,
        0
      ],
      "maximum_depth": 7,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 1,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 0,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 1,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0xb0": 20,
        "0xb1": 82
      }
    },
    {
      "event": "followup",
      "unix_ns": 1796243397932194800,
      "case": "ordinary-pickup",
      "later": [
        50,
        1,
        2,
        0,
        0,
        0,
        80,
        0,
        0,
        3
      ],
      "twice": [
        50,
        1,
        2,
        0,
        0,
        0,
        80,
        0,
        0,
        4
      ]
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243399397172000,
      "case": "fresh-key-and-death",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=028\n",
      "timer": "INTIM=0x24 remn=0x27 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243399408784600,
      "case": "fresh-key-and-death",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=faad A=32 X=0d Y=52 SP=f9 SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=232 CL=115\n",
      "timer": "INTIM=0x1e remn=0x15 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243399410984400,
      "case": "fresh-key-and-death",
      "before": [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        0,
        1,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 12,
        "0x81": 82,
        "0xa9": 0,
        "0xac": 1,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 0,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 1,
        "0xa1": 0,
        "0xa2": 255,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 12,
        "0x96": 82,
        "0x93": 20,
        "0x98": 82
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243400911358500,
      "case": "exit-normal-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=00 X=01 Y=00 SP=fb SR=sv-BdIZc\n",
      "tv": "FR=0026 SL=231 CL=073\n",
      "timer": "INTIM=0x1f remn=0x2f intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243400911876900,
      "case": "exit-normal-0",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=007\n",
      "timer": "INTIM=0x1e remn=0x39 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243400914076700,
      "case": "exit-normal-0",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243402407280400,
      "case": "exit-lethal-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243402418972400,
      "case": "exit-lethal-0",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=028\n",
      "timer": "INTIM=0x1e remn=0x32 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243402421179000,
      "case": "exit-lethal-0",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243403909698600,
      "case": "exit-killed-contact-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243403921351700,
      "case": "exit-killed-contact-0",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=028\n",
      "timer": "INTIM=0x1e remn=0x32 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243403923859200,
      "case": "exit-killed-contact-0",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection, not a natural route",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8,
        "0x85": 74,
        "0x86": 11,
        "0x87": 1
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243405402896400,
      "case": "exit-kill-other-hunter-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=058\n",
      "timer": "INTIM=0x24 remn=0x1d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243405414110500,
      "case": "exit-kill-other-hunter-0",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243405416347100,
      "case": "exit-kill-other-hunter-0",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "artificial simultaneous boundary actors; killed actor safe, surviving actor lethal",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 255,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8,
        "0x92": 81,
        "0x97": 8,
        "0x85": 74,
        "0x86": 11,
        "0x87": 1
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243406898788400,
      "case": "unlock-lethal-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243406911941600,
      "case": "unlock-lethal-0",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 8,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243408408270000,
      "case": "unlock-normal-0",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=00 X=01 Y=00 SP=fb SR=sv-BdIZc\n",
      "tv": "FR=0026 SL=231 CL=073\n",
      "timer": "INTIM=0x1f remn=0x2f intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243408410795500,
      "case": "unlock-normal-0",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        2
      ],
      "expected": [
        0,
        3,
        2,
        0
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 8,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243409907323400,
      "case": "exit-normal-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=01 X=02 Y=00 SP=fb SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=231 CL=079\n",
      "timer": "INTIM=0x1f remn=0x2d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243409908200400,
      "case": "exit-normal-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=010\n",
      "timer": "INTIM=0x1e remn=0x38 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243409910429400,
      "case": "exit-normal-1",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243411394024400,
      "case": "exit-lethal-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243411405788000,
      "case": "exit-lethal-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=031\n",
      "timer": "INTIM=0x1e remn=0x31 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243411408156200,
      "case": "exit-lethal-1",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243412895139000,
      "case": "exit-killed-contact-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243412907236900,
      "case": "exit-killed-contact-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=031\n",
      "timer": "INTIM=0x1e remn=0x31 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243412909774800,
      "case": "exit-killed-contact-1",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection, not a natural route",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160,
        "0x85": 74,
        "0x86": 159,
        "0x87": 2
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243414398915600,
      "case": "exit-kill-other-hunter-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=058\n",
      "timer": "INTIM=0x24 remn=0x1d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243414410455800,
      "case": "exit-kill-other-hunter-1",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=025\n",
      "timer": "INTIM=0x1e remn=0x33 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243414413135400,
      "case": "exit-kill-other-hunter-1",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "artificial simultaneous boundary actors; killed actor safe, surviving actor lethal",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 255,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160,
        "0x92": 81,
        "0x97": 160,
        "0x85": 74,
        "0x86": 159,
        "0x87": 2
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243415901348000,
      "case": "unlock-lethal-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243415915252700,
      "case": "unlock-lethal-1",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 159,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 159
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243417409366000,
      "case": "unlock-normal-1",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=01 X=02 Y=00 SP=fb SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=231 CL=079\n",
      "timer": "INTIM=0x1f remn=0x2d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243417411870000,
      "case": "unlock-normal-1",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        2
      ],
      "expected": [
        0,
        3,
        2,
        0
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 159,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 1,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243418911496400,
      "case": "exit-normal-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=00 X=01 Y=00 SP=fb SR=sv-BdIZc\n",
      "tv": "FR=0026 SL=231 CL=073\n",
      "timer": "INTIM=0x1f remn=0x2f intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243418911969300,
      "case": "exit-normal-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=007\n",
      "timer": "INTIM=0x1e remn=0x39 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243418914135800,
      "case": "exit-normal-2",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243420401385200,
      "case": "exit-lethal-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243420413226500,
      "case": "exit-lethal-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=028\n",
      "timer": "INTIM=0x1e remn=0x32 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243420415652400,
      "case": "exit-lethal-2",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243421912702700,
      "case": "exit-killed-contact-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243421924533500,
      "case": "exit-killed-contact-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=028\n",
      "timer": "INTIM=0x1e remn=0x32 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243421927120400,
      "case": "exit-killed-contact-2",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection, not a natural route",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8,
        "0x85": 74,
        "0x86": 11,
        "0x87": 1
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243423415652400,
      "case": "exit-kill-other-hunter-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=058\n",
      "timer": "INTIM=0x24 remn=0x1d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243423427101700,
      "case": "exit-kill-other-hunter-2",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=022\n",
      "timer": "INTIM=0x1e remn=0x34 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243423429430500,
      "case": "exit-kill-other-hunter-2",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "artificial simultaneous boundary actors; killed actor safe, surviving actor lethal",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 255,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8,
        "0x92": 81,
        "0x97": 8,
        "0x85": 74,
        "0x86": 11,
        "0x87": 1
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243424914461400,
      "case": "unlock-lethal-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243424928065800,
      "case": "unlock-lethal-2",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 8,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243426425020400,
      "case": "unlock-normal-2",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=00 X=01 Y=00 SP=fb SR=sv-BdIZc\n",
      "tv": "FR=0026 SL=231 CL=073\n",
      "timer": "INTIM=0x1f remn=0x2f intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243426427606000,
      "case": "unlock-normal-2",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        2
      ],
      "expected": [
        0,
        3,
        2,
        0
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 8,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 2,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 8
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243427921876000,
      "case": "exit-normal-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=01 X=02 Y=00 SP=fb SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=231 CL=079\n",
      "timer": "INTIM=0x1f remn=0x2d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243427922330600,
      "case": "exit-normal-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=010\n",
      "timer": "INTIM=0x1e remn=0x38 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243427924605200,
      "case": "exit-normal-3",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243429421565700,
      "case": "exit-lethal-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243429433394700,
      "case": "exit-lethal-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=031\n",
      "timer": "INTIM=0x1e remn=0x31 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243429435649300,
      "case": "exit-lethal-3",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243430921105400,
      "case": "exit-killed-contact-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243430932497000,
      "case": "exit-killed-contact-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=031\n",
      "timer": "INTIM=0x1e remn=0x31 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243430934738700,
      "case": "exit-killed-contact-3",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        100,
        3,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "expected": [
        100,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "boundary injection, not a natural route",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160,
        "0x85": 74,
        "0x86": 159,
        "0x87": 2
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243432429972500,
      "case": "exit-kill-other-hunter-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=058\n",
      "timer": "INTIM=0x24 remn=0x1d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243432441683700,
      "case": "exit-kill-other-hunter-3",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=01 X=02 Y=00 SP=f9 SR=sv-BdIzC\n",
      "tv": "FR=0026 SL=232 CL=025\n",
      "timer": "INTIM=0x1e remn=0x33 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243432444182000,
      "case": "exit-kill-other-hunter-3",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "artificial simultaneous boundary actors; killed actor safe, surviving actor lethal",
      "fixture": {
        "0x80": 74,
        "0x81": 167,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 1,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 255,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160,
        "0x92": 81,
        "0x97": 160,
        "0x85": 74,
        "0x86": 159,
        "0x87": 2
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243433937753300,
      "case": "unlock-lethal-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=fd00 A=01 X=ff Y=00 SP=fb SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=010 CL=-56\n",
      "timer": "INTIM=0x25 remn=0x03 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243433952354000,
      "case": "unlock-lethal-3",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        2,
        2,
        2,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "expected": [
        0,
        2,
        2,
        2
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 159,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 159
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243435454500900,
      "case": "unlock-normal-3",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=01 X=02 Y=00 SP=fb SR=sv-BdIzc\n",
      "tv": "FR=0026 SL=231 CL=079\n",
      "timer": "INTIM=0x1f remn=0x2d intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243435456915200,
      "case": "unlock-normal-3",
      "before": [
        0,
        3,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        2
      ],
      "expected": [
        0,
        3,
        2,
        0
      ],
      "maximum_depth": 4,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 159,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 3,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 0,
        "0xa6": 4,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 0,
        "0xa1": 0,
        "0xa2": 0,
        "0xa3": 0,
        "0xa4": 0,
        "0x91": 74,
        "0x96": 160
      }
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243436956795600,
      "case": "exit175",
      "minimum": 251,
      "depth": 4,
      "cpu": "PC=f21a A=00 X=01 Y=00 SP=fb SR=sv-BdIZc\n",
      "tv": "FR=0026 SL=231 CL=070\n",
      "timer": "INTIM=0x1f remn=0x30 intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "stack_low",
      "unix_ns": 1796243436957334800,
      "case": "exit175",
      "minimum": 249,
      "depth": 6,
      "cpu": "PC=fcee A=00 X=01 Y=00 SP=f9 SR=sv-BdIZC\n",
      "tv": "FR=0026 SL=232 CL=004\n",
      "timer": "INTIM=0x1e remn=0x3a intv=TIM64T TIMINT=false\n"
    },
    {
      "event": "health_case",
      "unix_ns": 1796243436959599400,
      "case": "exit175",
      "before": [
        0,
        3,
        2,
        0,
        1,
        0,
        0,
        0,
        0,
        1
      ],
      "actual": [
        175,
        3,
        2,
        1,
        1,
        0,
        117,
        1,
        0,
        0
      ],
      "expected": [
        175,
        3,
        2,
        1
      ],
      "maximum_depth": 6,
      "tv": "top: 29, bottom: 242, total: 262\n",
      "note": "injected state; real input",
      "fixture": {
        "0x80": 74,
        "0x81": 1,
        "0xa9": 0,
        "0xac": 3,
        "0xba": 0,
        "0xb3": 0,
        "0x88": 1,
        "0x84": 0,
        "0xaa": 0,
        "0xab": 0,
        "0xe0": 0,
        "0xe1": 0,
        "0xe2": 0,
        "0xe3": 0,
        "0xaf": 2,
        "0xae": 0,
        "0xb2": 1,
        "0xa6": 1,
        "0xc8": 0,
        "0xcf": 0,
        "0xd6": 0,
        "0xa0": 255,
        "0xa1": 255,
        "0xa2": 255,
        "0xa3": 255,
        "0xa4": 255
      }
    }
  ],
  "own_regular_stress": 39908,
  "developer_regular_stress": 99770,
  "developer_natural_regular": 25482,
  "production_diff_files": [
    ".github/workflows/health-final-d-crosscheck.yml",
    ".github/workflows/health-final-d-evidence.yml",
    ".github/workflows/health-final-d.yml",
    "health-final-d-audit/axes.py",
    "health-final-d-audit/cpu_domains.py",
    "health-final-d-audit/deadline.py",
    "health-final-d-audit/evidence.py",
    "health-final-d-audit/native_events.py"
  ],
  "deadline": [
    {
      "event": "deadline_witness",
      "unix_ns": 1796243917099463400,
      "target": 3882,
      "tv": "FR=3881 SL=257 CL=-47\n",
      "cpu": "PC=f264 A=8c X=03 Y=52 SP=ff SR=Sv-BdIzC\n",
      "timer": "INTIM=0x01 remn=0x1f intv=TIM64T TIMINT=false\n",
      "ROM_bytes": [
        173,
        132,
        2,
        48,
        2,
        208,
        249,
        76
      ],
      "video_bank_bytes": [
        173,
        132,
        2,
        48,
        2,
        208,
        249,
        76
      ]
    },
    {
      "event": "deadline_summary",
      "unix_ns": 1796243917100106200,
      "target": 3882,
      "raster": "top: 29, bottom: 242, total: 262\n",
      "status": "bounded PASS"
    }
  ]
}

## Självständig native testkod – native_events.py

"""Independent HEALTH native event fixtures. Initial RAM injection, not natural play."""
import os,sys,re,json,hashlib
from pathlib import Path
from time import monotonic
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
rom=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
expect_hash=os.environ.get('HEALTH_EXPECT_HASH','dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd')
assert hashlib.sha256(rom.read_bytes()).hexdigest()==expect_hash
CNEG=os.environ.get('HEALTH_C_NEGATIVE')=='1'
cases=[]
base={0x80:12,0x81:82,0xa9:0,0xac:1,0xba:0,0xb3:0,0x88:1,0x84:0,0xaa:0,0xab:0,0xe0:0,0xe1:0,0xe2:0,0xe3:0,0xaf:0,0xae:0,0xb2:0,0xa6:1,0xc8:0,0xcf:0,0xd6:0,**{0xa0+i:0 for i in range(5)}}
def add(name,patch,buttons,expected,follow=None,note='injected state; real input'):
 cases.append((name,patch,buttons,expected,follow,note))
add('fresh-key-K1',{0xa0:1,0x91:12,0x96:82},[],(0,1,1,0), (50,1,2,0))
for score in (0,450):
 for lives in (1,2,3):
  st=f'{score:06d}'
  add(f'fatal-arrival-{score}-{lives}',{0xa0:255,0x91:20,0x96:82,0xaf:1,0xb0:20,0xb1:82,0xac:lives,0xaa:score&255,0xab:score>>8,0xe0:int(st[4:6],16),0xe1:int(st[2:4],16),0xe2:int(st[:2],16),0xc8:int(st[4:6],16),0xcf:int(st[2:4],16),0xd6:int(st[:2],16)},['RIGHT'],(score,lives-1,1,2),note='valid nonoverlapping initial player/NPC; joystick creates contact')
add('ordinary-pickup',{0xaf:1,0xb0:20,0xb1:82,0x88:0},['RIGHT'],(50,1,2,0),(50,1,2,0))
add('fresh-key-and-death',{0xa0:1,0x91:12,0x96:82,0xa2:255,0x93:20,0x98:82},['RIGHT'],(0,0,1,2))
for room in range(4):
 bottom=room&1;py=167 if bottom else 1;ny=160 if bottom else 8;direct='DOWN' if bottom else 'UP'
 common={0xba:room,0x80:74,0x81:py,0xaf:2,0xb2:1,0x91:74,0x96:ny,0xa6:4,0xac:3}
 add(f'exit-normal-{room}',common,[direct],(100,3,2,1))
 add(f'exit-lethal-{room}',dict(common,**{})|{0xa0:255},[direct],(0,2,2,2),note='boundary injection: bottom NPC y160 is outside legal walkable 8x9 box; top contact already exists before crossing')
 shot={0x84:1,0x85:74,0x86:159 if bottom else 11,0x87:2 if bottom else 1}
 add(f'exit-killed-contact-{room}',common|{0xa0:255}|shot,[direct],(100,3,2,1),note='boundary injection, not a natural route')
 add(f'exit-kill-other-hunter-{room}',common|{0xa0:255,0xa1:255,0x92:81,0x97:ny}|shot,[direct],(0,2,2,2),note='artificial simultaneous boundary actors; killed actor safe, surviving actor lethal')
 add(f'unlock-lethal-{room}',common|{0x81:159 if bottom else 8,0xb2:0,0xa0:255,0x96:159 if bottom else 8},[direct],(0,2,2,2))
 add(f'unlock-normal-{room}',common|{0x81:159 if bottom else 8,0xb2:0},[direct],(0,3,2,0))
add('exit175',{0xba:0,0x80:74,0x81:1,0xaf:2,0xb2:1,0xac:3,**{0xa0+i:255 for i in range(5)}},['UP'],(175,3,2,1))
if CNEG:cases=[x for x in cases if x[0]=='fresh-key-K1' or x[0].startswith('fatal-arrival') or x[0]=='exit175']
def state(s):
 v=peek(s,[0xaa,0xab,0xac,0xaf,0xb3,0xb2,0xa9,0xc8,0xcf,0xd6,0xf6])
 return [v[0]+256*v[1],*v[2:]]
results=[];maximum=0
for name,patch,buttons,expected,follow,note in cases:
 with Session([str(BIN),'HEADLESS',str(rom)],name,session_limit=90) as s:
  s.receive(monotonic()+30)
  for _ in range(24):s.command('STEP FRAME')
  s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME');controller(s,None)
  fixture=base|patch
  for a,v in fixture.items():s.command(f'POKE 0x{a:04x} 0x{v:02x}')
  for button in buttons:s.command('STICK LEFT '+button)
  before=state(s);sp=int(re.search(r'SP=([0-9a-f]+)',s.command('CPU').decode(),re.I)[1],16)
  minimum=sp;fr=int(re.search(r'FR=(\d+)',s.command('TV').decode())[1])
  while True:
   s.command('CLEAR BREAKS');s.command(f'BREAK FR {fr+1}')
   for limit in (minimum-1,minimum-2):s.command(f'BREAK SP 0x{limit:02x}')
   msg=s.command('RUN').decode();cpu=s.command('CPU').decode();tv=s.command('TV').decode()
   if 'SP->' in msg:
    minimum=int(re.search(r'SP=([0-9a-f]+)',cpu,re.I)[1],16)
    record('stack_low',case=name,minimum=minimum,depth=255-minimum,cpu=cpu,tv=tv,timer=s.command('RIOT TIMER').decode())
    assert minimum>=0xf6
   if int(re.search(r'FR=(\d+)',tv)[1])>fr:break
   assert 'SP->' in msg
  s.command('CLEAR BREAKS')
  actual=state(s);tv=s.command('TV FRAME').decode();maximum=max(maximum,255-minimum)
  assert 'total: 262' in tv,(name,tv)
  is_core=name=='fresh-key-K1' or name.startswith('fatal-arrival')
  if CNEG and is_core:
   assert actual[:4]!=list(expected),(name,'negative C unexpectedly repaired',actual)
  elif not CNEG:
   assert actual[:4]==list(expected),(name,actual,expected)
   if 'unlock-lethal' in name:assert actual[4]==0,(name,actual)
   if 'unlock-normal' in name:assert actual[4]==1,(name,actual)
   if name.startswith('fatal-arrival'):assert actual[6:9]==before[6:9],(name,'BEST changed',before,actual)
   assert actual[2]!=3,(name,'transient fresh key escaped',actual)
  record('health_case',case=name,before=before,actual=actual,expected=list(expected),maximum_depth=255-minimum,tv=tv,note=note,fixture={hex(k):v for k,v in fixture.items()})
  s.command(f'SCREENSHOT {out/(name+".png")}')
  if follow and not CNEG:
   controller(s,None);s.command('STEP FRAME');later=state(s);assert later[:4]==list(follow),(name,later,follow)
   s.command('STEP FRAME');twice=state(s);assert twice[0]==later[0],(name,'duplicate reward',later,twice)
   record('followup',case=name,later=later,twice=twice)
  results.append(dict(case=name,actual=actual,expected=expected,depth=255-minimum))
(out/'summary.json').write_text(json.dumps(dict(negative_control=CNEG,cases=results,max_observed_stack=maximum),indent=2))
record('health_summary',negative_control=CNEG,cases=len(results),max_observed_stack=maximum,status='negative baseline reproduced' if CNEG else 'directed PASS')


## CPU-domäner – cpu_domains.py

import sys,re,json,collections
from pathlib import Path
sys.path.insert(0,'/tmp/health-py65')
from py65.devices.mpu6502 import MPU
r=Path(__file__).parent
rom=Path(sys.argv[1]).read_bytes()
sy={p[0]:int(p[1],16) for l in (Path(sys.argv[1]).parent/'map-service.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
class Bus:
 def __init__(self):self.ram=[0]*128;self.other=[0]*4096;self.bank=2;self.hot=[]
 def __getitem__(self,a):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6
   return rom[self.bank*4096+(a&4095)]
  if a&0x280==0x80:return self.ram[a&127]
  return self.other[a]
 def __setitem__(self,a,v):
  a &=8191
  if a>=4096:
   if 0x1ff6<=a<=0x1ff9:self.bank=a-0x1ff6;self.hot.append((a,self.bank))
  elif a&0x280==0x80:self.ram[a&127]=v&255
  else:self.other[a]=v&255
b=Bus();c=MPU(memory=b)
def call(label,A=0,X=0,Y=0):
 b.bank=2;c.pc=sy[label];c.sp=253;c.a=A;c.x=X;c.y=Y;c.p=0x24;b[0xfe]=0xff;b[0xff]=1;c.processorCycles=0;n=0;low=c.sp
 while c.pc!=0x200:
  c.step();n+=1;low=min(low,c.sp)
  assert n<10000,(label,c.pc)
 return c.processorCycles,255-low
s=1;seen=set();joint=collections.Counter();maxrej=0;maxcy=0;worst=None
for _ in range(65535):
 b[0xad]=s&255;b[0xe4]=s>>8
 call('Random');nxt=b[0xad]+256*b[0xe4];assert nxt==(s>>1)^(0xb400 if s&1 else 0);seen.add(nxt)
 b[0xad]=s&255;b[0xe4]=s>>8
 cy,depth=call('ChooseCarrier');acc=b[0xad]+256*b[0xe4];assert 1<=acc<=0xf000 and b[0xae]==acc%5
 if cy>maxcy:maxcy=cy;worst=s
 if 1<=s<=0xf000:
  b[0xad]=s&255;b[0xe4]=s>>8
  call('InitForms');f=tuple((b[0x9b+i]>>2)&3 for i in range(5));assert f==tuple((s>>(2*(4-i)))&3 for i in range(5));joint[f,s%5]+=1
 s=nxt
assert len(seen)==65535 and s==1 and len(joint)==5120 and set(joint.values())=={12}
print(json.dumps(dict(test='actual6502_RNG',cycle=len(seen),accepted=61440,joint=len(joint),multiplicity=12,max_choose_cycles=maxcy,worst_start=worst)))
# Execute original overlap predicate for all modular displacement pairs.
for dx in range(256):
 for dy in range(256):
  b[0x8c]=dx;b[0x8d]=dy;b[0x91]=0;b[0x96]=0
  call('Overlap');expected=((dx+7)&255)<15 and ((dy+8)&255)<17;assert bool(c.p&1)==expected
print(json.dumps(dict(test='actual6502_overlap',pairs=65536,inline_equivalent=True)))
# Score awards: BCD/native agreement, cap, life gate once, floor handled by ShotTarget.
for n in (0,450,485,495,500,1450,1490,64500,65520,65535):
 for add in (15,50,100):
  st=f'{n:06d}';b[0xaa]=n&255;b[0xab]=n>>8
  for a,v in zip((0xe0,0xe1,0xe2),(int(st[4:6],16),int(st[2:4],16),int(st[:2],16))):b[a]=v
  b[0xe3]=0x66;b[0xac]=3
  call('AddScore',A=add);expect=min(65535,n+add);assert b[0xaa]+256*b[0xab]==expect
  actual=sum(((b[a]>>4)*10+(b[a]&15))*100**i for i,a in enumerate((0xe0,0xe1,0xe2)));assert actual==expect,(n,add,actual)
print(json.dumps(dict(test='actual6502_score',cases=33)))

for room in range(4):
 for tier in range(12):
  b[0xba]=room;b[0xa9]=tier;b[0xb3]=1;b[0xad]=123;b[0xe4]=45
  call('FinalNextRoom');assert b[0xba]in range(4) and b[0xba]!=room and b[0xa9]==min(11,tier+1)
  b[0xba]=room;b[0xa9]=tier;b[0xb3]=2;b[0xad]=123;b[0xe4]=45
  call('FinalNextRoom');assert b[0xba]!=room and b[0xa9]==tier
print(json.dumps(dict(test='endless_progression',cases=96,death_does_not_increment=True,no_immediate_repeat=True,cap=11)))
# Earn every extra life, recross same boundary, check once-only gate.
b[0xac]=3;b[0xe3]=0
for threshold in range(500,65501,1000):
 for a in range(2):
  n=threshold-15;st=f'{n:06d}';b[0xaa]=n&255;b[0xab]=n>>8
  for addr,val in zip((0xe0,0xe1,0xe2),(int(st[4:6],16),int(st[2:4],16),int(st[:2],16))):b[addr]=val
  old=b[0xac];call('AddScore',A=15);assert b[0xac]==old+(a==0),(threshold,a,b[0xac],old)
assert b[0xac]==69
print(json.dumps(dict(test='extra_life',thresholds=66,recrosses=66,max_earned_lives=69)))


## Delvis blockerade diagonaler – axes.py

import sys,json,hashlib
from pathlib import Path
from time import monotonic
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rom/fullgame'))
from capture import Session,BIN,record
from replay import peek
from door_trial import controller
from scenarios import inp
from map_bank import load_maps
from build import ROOT,HERE
rom=Path(sys.argv[1])
maps=list(load_maps(ROOT,HERE).values())
def free(g,x,y):
 return 0<=x<=152 and 0<=y<=159 and all(g[yy//8][xx//4]=='.' for yy in (y,y+8) for xx in (x,x+4,x+7))
cases=[]
for m,g in enumerate(maps):
 for dx in (-1,1):
  for dy in (-1,1):
   for blocked in ('x','y'):
    found=None
    for y in range(10,157):
     for x in range(5,147):
      if not free(g,x,y):continue
      hx=free(g,x+dx,y);nx=x+dx if hx else x;vy=free(g,nx,y+dy)
      if (not hx and vy if blocked=='x' else hx and not vy):found=(m,x,y,dx,dy,nx,y+dy if vy else y,blocked);break
     if found:break
    assert found;cases.append(found)
with Session([str(BIN),'HEADLESS',str(rom.resolve())],'HEALTH-partial-diagonal',session_limit=180) as s:
 s.receive(monotonic()+30)
 for _ in range(24):s.command('STEP FRAME')
 s.command('STICK LEFT FIRE');s.command('STEP FRAME');s.command('STICK LEFT NOFIRE');s.command('STEP FRAME')
 for m,x,y,dx,dy,ex,ey,b in cases:
  controller(s,None);s.command('STICK LEFT NOFIRE')
  for addr,val in {0x80:x,0x81:y,0xa9:0,0xac:3,0xba:m,0xb3:0,0x84:0,0x88:0,0xaf:0,0xb2:0,**{0xa0+i:0 for i in range(5)}}.items():s.command(f'POKE 0x{addr:04x} 0x{val:02x}')
  inp(s,'RIGHT' if dx>0 else 'LEFT','DOWN' if dy>0 else 'UP')
  s.command('STEP FRAME');actual=peek(s,[0x80,0x81]);assert actual==[ex,ey],(m,x,y,dx,dy,actual,ex,ey)
  record('partial_axis',map=m,start=[x,y],direction=[dx,dy],blocked=b,actual=actual,total=s.command('TV FRAME').decode())
 record('partial_axis_summary',cases=len(cases),pass_count=len(cases),directed_initial_RAM=True,actual_input=True)


## Bankvaliderat deadlineprov – deadline.py

import sys,random,re,json,hashlib
from pathlib import Path
from time import monotonic
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'rom/fullgame'))
from capture import Session,BIN,record
from door_trial import controller
from phase import symbols
from replay import peek
rom=Path(sys.argv[1]).resolve();sy=symbols(rom.parent/'video.sym');pc=int(sy['Overscan'],16);rng=random.Random(911);target=3882
def inputs(s,i):
 if i%9==0:
  controller(s,rng.choice(['LEFT','RIGHT','UP','DOWN',None]));s.command('STICK LEFT FIRE' if rng.random()<.25 else 'STICK LEFT NOFIRE')
 if i%9==2:s.command('STICK LEFT NOFIRE')
 if i%1800==1799:s.command('PANEL HOLD RESET')
 if i%1800==0 and i>0:s.command('PANEL RELEASE RESET')
with Session([str(BIN),'HEADLESS',str(rom)],'HEALTH-911-deadline',session_limit=360) as s:
 s.receive(monotonic()+30)
 for i in range(target-1):inputs(s,i);s.command('STEP FRAME')
 inputs(s,target-1)
 s.command(f'BREAK PC 0x{pc:04x}')
 expected=list(rom.read_bytes()[pc-0xf000:pc-0xf000+8])
 for k in range(500):
  reply=s.command('RUN').decode();tv=s.command('TV').decode();sl=int(re.search(r'SL=(\d+)',tv)[1])
  if sl>=240:
   actual=peek(s,range(pc,pc+8))
   if actual!=expected:continue
   t=s.command('RIOT TIMER').decode();record('deadline_witness',target=target,tv=tv,cpu=s.command('CPU').decode(),timer=t,ROM_bytes=actual,video_bank_bytes=expected)
   assert 'TIMINT=false' in t,t
   assert int(re.search(r'INTIM=0x([0-9a-f]+)',t,re.I)[1],16)<0x80,t
   break
 else:raise AssertionError('No bank-validated late overscan point')
 s.command('CLEAR BREAKS');s.command('STEP FRAME');v=s.command('TV FRAME').decode();assert 'total: 262' in v,v
 record('deadline_summary',target=target,raster=v,status='bounded PASS')


## Arkivkontroll – evidence.py

import os,sys,json,zipfile,hashlib,subprocess,base64,io
from pathlib import Path
root=Path(os.environ['RUNNER_TEMP'])/'health-evidence';root.mkdir(exist_ok=True)
repo='Odourman/let-me-out'
def api(p):return json.loads(subprocess.check_output(['gh','api',p]))
runs=[46963774446,46964232913,46931244084,46932523760];arts=[];summary={'runs':runs,'artifacts':[],'own_stress':[],'developer_stress':[],'developer_natural':[]}
def rows(p):
 for l in p.open(errors='replace'):
  if l.startswith('{'):
   try:yield json.loads(l)
   except ValueError:pass
for run in runs:
 for a in api(f'repos/{repo}/actions/runs/{run}/artifacts')['artifacts']:
  dest=root/str(run)/a['name'];dest.mkdir(parents=True,exist_ok=True)
  zp=dest.with_suffix('.zip')
  with zp.open('wb') as f:subprocess.run(['gh','api',f'repos/{repo}/actions/artifacts/{a["id"]}/zip'],stdout=f,check=True)
  data=zp.read_bytes();sha=hashlib.sha256(data).hexdigest();assert a['digest']=='sha256:'+sha
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   assert z.testzip() is None
   for n in z.namelist():assert '..' not in Path(n).parts and not n.startswith('/')
   z.extractall(dest)
  a2={'run':run,'id':a['id'],'name':a['name'],'size':len(data),'sha256':sha};summary['artifacts'].append(a2);arts.append((a2,dest))
  for p in list(dest.rglob('*.jsonl'))+list(dest.rglob('*.log')):
   for x in rows(p):
    ev=x.get('event')
    if ev=='stress_summary':
     assert x['completed']==10000 and x['hist']=={'262':9977} and x['bad']==[]
     summary['own_stress' if run==46963774446 else 'developer_stress'].append(x|{'artifact':a['name']})
    if ev=='finish' and run==46931244084:
     assert x['scanlines']['40']==1 and x['scanlines']['262']==x['frames']-1
     summary['developer_natural'].append(x|{'artifact':a['name']})
native=next(p for a,p in arts if a['name']=='HEALTH-FINAL-D-INDEPENDENT-NATIVE')
D=(native/'build1/let-me-out.bin').read_bytes();C=(native/'C/let-me-out.bin').read_bytes();assert hashlib.sha256(D).hexdigest()=='dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd'
assert D==(native/'build2/let-me-out.bin').read_bytes();assert hashlib.sha256(C).hexdigest()=='90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3'
summary['bank_changed_bytes']=[sum(x!=y for x,y in zip(C[k:k+4096],D[k:k+4096]))for k in range(0,16384,4096)]
assert summary['bank_changed_bytes']==[0,0,1050,0]
summary['events_D']=json.loads((native/'events-D/summary.json').read_text());summary['events_C']=json.loads((native/'events-C/summary.json').read_text())
summary['cpu_domains']=[json.loads(l)for l in(native/'cpu-domains.jsonl').open()]
summary['raw_case_rows']=[x for x in rows(native/'events-D.jsonl')if x.get('event')in('health_case','stack_low','followup')]
summary['own_regular_stress']=sum(x['hist']['262']for x in summary['own_stress']);summary['developer_regular_stress']=sum(x['hist']['262']for x in summary['developer_stress'])
summary['developer_natural_regular']=sum(x['scanlines']['262']for x in summary['developer_natural'])
assert len(summary['own_stress'])==4 and len(summary['developer_stress'])==10 and len(summary['developer_natural'])==6
summary['production_diff_files']=subprocess.check_output(['git','diff','--name-only','ee14c4f8ab990ed1c482752107bc20906b572ddc','HEAD'],text=True).splitlines()
assert all(x.startswith(('health-final-d-audit/','.github/workflows/health-final-d'))for x in summary['production_diff_files'])
(root/'SUMMARY.json').write_text(json.dumps(summary,indent=2))
# Exact timer test against newly rebuilt D, with ROM opcode validation of the mapped bank.
log=root/'deadline911.jsonl'
with log.open('w')as f:subprocess.run([sys.executable,'health-final-d-audit/deadline.py',str(native/'build1/let-me-out.bin')],stdout=f,stderr=subprocess.STDOUT,check=True)
summary['deadline']=[x for x in rows(log)if x.get('event')in('deadline_witness','deadline_summary')]
(root/'SUMMARY.json').write_text(json.dumps(summary,indent=2))
print('HEALTH_VERIFIED_SUMMARY_BEGIN');print(json.dumps(summary,separators=(',',':')));print('HEALTH_VERIFIED_SUMMARY_END')
# Retain a compact permanent bundle of actual native logs/build and source.
paths=[p for p in native.rglob('*')if p.is_file()and not str(p.relative_to(native)).startswith(('build2/','C/'))]
paths += [native/'C/let-me-out.bin',root/'SUMMARY.json',log]
bundle=root/'HEALTH_FINAL_D_NATIVE_EVIDENCE.zip'
with zipfile.ZipFile(bundle,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as z:
 for p in paths:z.write(p,('native/'+str(p.relative_to(native)))if p.is_relative_to(native)else p.name)
 for p in Path('health-final-d-audit').glob('*.py'):z.write(p,'source/'+p.name)
assert zipfile.ZipFile(bundle).testzip()is None
data=bundle.read_bytes();print('HEALTH_BUNDLE_META',json.dumps({'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}))
print('HEALTH_BUNDLE_BASE64_BEGIN');print(base64.b64encode(data).decode());print('HEALTH_BUNDLE_BASE64_END')


## Exakta GitHub Actions-recept

Huvudkörning46963774446:

name: HEALTH Final D independent renewed audit
on:
  push:
    branches: [audit/health-final-d-20261202]
    paths: ['.github/workflows/health-final-d.yml','health-final-d-audit/native_events.py','health-final-d-audit/cpu_domains.py']
permissions:
  contents: read
jobs:
  native:
    runs-on: ubuntu-24.04
    timeout-minutes: 18
    steps:
      - uses: actions/checkout@v4
      - run: |
          sudo apt-get update
          sudo apt-get install -y dasm python3-pil python3-numpy libsdl2-2.0-0 libgl1
          sudo mkdir -p /workspace/.g5ar-env01/bin
          sudo chown "$USER" /workspace/.g5ar-env01/bin
          curl -fL https://github.com/JetSetIlly/Gopher2600/releases/download/v0.57.2/gopher2600_linux_amd64 -o /workspace/.g5ar-env01/bin/gopher2600
          chmod +x /workspace/.g5ar-env01/bin/gopher2600
          echo '801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da  /workspace/.g5ar-env01/bin/gopher2600' | sha256sum -c
          python3 -m pip install --break-system-packages --target /tmp/health-py65 py65==1.2.0
      - name: Native exact D twice and preserved C
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/health-d"
          mkdir -p "$r"
          base="--polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch"
          cd rom/fullgame
          for n in build1 build2; do
            python3 build_finish.py $base --event-priority --dasm /usr/bin/dasm --out "$r/$n" >"$r/$n.log" 2>&1 || { tail -50 "$r/$n.log"; exit 1; }
            echo "dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd  $r/$n/let-me-out.bin" | sha256sum -c
          done
          cmp "$r/build1/let-me-out.bin" "$r/build2/let-me-out.bin"
          python3 build_finish.py $base --dasm /usr/bin/dasm --out "$r/C" >"$r/C.log" 2>&1
          echo "90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3  $r/C/let-me-out.bin" | sha256sum -c
          dpkg-query -W dasm | tee "$r/dasm-version.txt"
          git diff --name-only >"$r/generated-files.txt"
      - name: Independent K1 E1 original negatives and repair
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/health-d"
          python3 health-final-d-audit/native_events.py "$r/build1/let-me-out.bin" "$r/events-D" >"$r/events-D.jsonl" 2>&1 || { tail -25 "$r/events-D.jsonl"; exit 1; }
          HEALTH_C_NEGATIVE=1 HEALTH_EXPECT_HASH=90c1b4e55da037e12baa970628b7ef9ba9c345f4d644390003f87806845809a3 python3 health-final-d-audit/native_events.py "$r/C/let-me-out.bin" "$r/events-C" >"$r/events-C.jsonl" 2>&1 || { tail -25 "$r/events-C.jsonl"; exit 1; }
          grep '"event": "health_summary"' "$r/"events-*.jsonl
      - name: Full CPU RNG and life threshold domains
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/health-d"
          python3 health-final-d-audit/cpu_domains.py "$r/build1/let-me-out.bin" >"$r/cpu-domains.jsonl" 2>&1 || { cat "$r/cpu-domains.jsonl"; exit 1; }
          cat "$r/cpu-domains.jsonl"
      - name: Native walls doors lifecycle banks
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/health-d"
          cd rom/fullgame
          for spec in "probe_fast_box.py box" "probe_polish_rules.py rules" "probe_finish_lifecycle.py lifecycle" "prove_boot.py boot"; do
            set -- $spec
            if test "$2" = box; then
              python3 "$1" "$r/build1/let-me-out.bin" >"$r/$2.jsonl" 2>&1
            else
              python3 "$1" "$r/build1/let-me-out.bin" "$r/$2" >"$r/$2.jsonl" 2>&1
            fi
          done
          grep -hE '"event": "(box_summary|best|lifecycle|boot)"' "$r/"{box,rules,lifecycle,boot}.jsonl
      - name: Hash all evidence
        if: always()
        run: |
          cd "$RUNNER_TEMP/health-d"
          find . -type f -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: HEALTH-FINAL-D-INDEPENDENT-NATIVE
          path: ${{ runner.temp }}/health-d/
  stress:
    strategy:
      fail-fast: false
      matrix:
        seed: [911,313,101,1223]
    runs-on: ubuntu-24.04
    timeout-minutes: 16
    steps:
      - uses: actions/checkout@v4
      - run: |
          sudo apt-get update
          sudo apt-get install -y dasm python3-pil libsdl2-2.0-0 libgl1
          sudo mkdir -p /workspace/.g5ar-env01/bin
          sudo chown "$USER" /workspace/.g5ar-env01/bin
          curl -fL https://github.com/JetSetIlly/Gopher2600/releases/download/v0.57.2/gopher2600_linux_amd64 -o /workspace/.g5ar-env01/bin/gopher2600
          chmod +x /workspace/.g5ar-env01/bin/gopher2600
          echo '801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da  /workspace/.g5ar-env01/bin/gopher2600' | sha256sum -c
      - name: Independent former-fault seed
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/health-d"
          mkdir -p "$r"
          cd rom/fullgame
          python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /usr/bin/dasm --out "$r/build" >"$r/build.log" 2>&1
          echo "dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd  $r/build/let-me-out.bin" | sha256sum -c
          python3 stress_finish.py "$r/build/let-me-out.bin" ${{ matrix.seed }} >"$r/stress.jsonl" 2>&1
          grep '"event": "stress_summary"' "$r/stress.jsonl"
          python3 - "$r/stress.jsonl" <<'PY'
          import json,sys
          x=next(x for l in open(sys.argv[1])if l.startswith('{')and(x:=json.loads(l)).get('event')=='stress_summary')
          assert x['completed']==10000 and x['hist']=={'262':9977} and x['bad']==[],x
          PY
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: HEALTH-FINAL-D-STRESS-${{ matrix.seed }}
          path: ${{ runner.temp }}/health-d/


Stella/diagonaler46964232913:

name: HEALTH Final D independent Stella and axes
on:
  push:
    branches: [audit/health-final-d-20261202]
    paths: ['.github/workflows/health-final-d-crosscheck.yml']
permissions:
  contents: read
jobs:
  stella:
    runs-on: ubuntu-24.04
    timeout-minutes: 8
    steps:
      - uses: actions/checkout@v4
      - run: sudo apt-get update && sudo apt-get install -y python3-pil dasm stella xvfb xauth xdotool x11-utils libgl1-mesa-dri ffmpeg
      - name: Native exact D and stock Stella
        run: |
          set -euxo pipefail
          cd rom/fullgame
          r="$RUNNER_TEMP/stella"
          mkdir -p "$r/profile" "$r/shots"
          python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /usr/bin/dasm --out "$r/build" >"$r/build.log" 2>&1
          echo "dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd  $r/build/let-me-out.bin" | sha256sum -c
          dpkg-query -W stella | tee "$r/version.txt"
          export SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1 SDL_RENDER_DRIVER=software
          xvfb-run -a -e "$r/xvfb.log" -s '-screen 0 1600x1200x24 -nolisten tcp' bash -c '
            set -euxo pipefail
            r="$1"; export HOME="$r/profile" XDG_CONFIG_HOME="$r/profile" SDL_VIDEODRIVER=x11
            xdpyinfo >"$r/display.txt"
            stella -video software -audio.enabled 0 -format NTSC -type F6 -ss1x 1 -sssingle 0 -snapname rom -snapsavedir "$r/shots" "$r/build/let-me-out.bin" >"$r/stella.stdout" 2>"$r/stella.stderr" &
            p=$!; trap "kill $p 2>/dev/null || true" EXIT
            window=""
            for i in $(seq 1 60); do
              kill -0 "$p" || break
              window="$(xdotool search --onlyvisible --name . 2>/dev/null | tail -1 || true)"
              test -z "$window" || break
              sleep .25
            done
            xwininfo -root -tree >"$r/windows.txt"
            test -n "$window"
            xdotool windowfocus --sync "$window"; xdotool key F12
            xdotool keydown space; sleep .3; xdotool keyup space; sleep .5; xdotool key F12
            for key in Right Up Left Down; do
              xdotool keydown "$key"; sleep .3; xdotool keyup "$key"; xdotool key F12; sleep .2
            done
            xdotool keydown space; sleep .2; xdotool keyup space; sleep .5; xdotool key F12
          ' _ "$r" | tee "$r/visual.log"
          find "$r/shots" -name '*.png' -print
          test "$(find "$r/shots" -name '*.png' | wc -l)" -ge 5
      - name: Validate and expose native snapshots
        if: always()
        run: |
          python3 - "$RUNNER_TEMP/stella" <<'PY'
          import sys,base64,json,hashlib
          from pathlib import Path
          from PIL import Image
          root=Path(sys.argv[1])
          for p in sorted((root/'shots').glob('*.png')):
            im=Image.open(p).convert('RGB');assert len(im.getcolors(im.width*im.height))>2
            print('HEALTH_STELLA_IMAGE_BASE64',p.name,base64.b64encode(p.read_bytes()).decode())
            print('HEALTH_STELLA_IMAGE',json.dumps(dict(name=p.name,size=im.size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
          PY
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: HEALTH-FINAL-D-STELLA
          path: ${{ runner.temp }}/stella/

  axes:
    runs-on: ubuntu-24.04
    timeout-minutes: 8
    steps:
      - uses: actions/checkout@v4
      - run: |
          sudo apt-get update
          sudo apt-get install -y dasm python3-pil libsdl2-2.0-0 libgl1
          sudo mkdir -p /workspace/.g5ar-env01/bin
          sudo chown "$USER" /workspace/.g5ar-env01/bin
          curl -fL https://github.com/JetSetIlly/Gopher2600/releases/download/v0.57.2/gopher2600_linux_amd64 -o /workspace/.g5ar-env01/bin/gopher2600
          chmod +x /workspace/.g5ar-env01/bin/gopher2600
      - name: Rebuild D and physical partial-axis controls
        run: |
          set -euxo pipefail
          r="$RUNNER_TEMP/axes"
          mkdir -p "$r"
          cd rom/fullgame
          python3 build_finish.py --polish --new-gait --aggression 5 --fast-box --animation-polish --curve-audio --music-v4 --fair-key --dual-priority --fast-touch --event-priority --dasm /usr/bin/dasm --out "$r/build" >"$r/build.log" 2>&1
          echo "dc5953da936719b98f941f01c24d02463a18d071d9c59ca1157dab3f09d36edd  $r/build/let-me-out.bin" | sha256sum -c
          cd ../..
          python3 health-final-d-audit/axes.py "$r/build/let-me-out.bin" >"$r/axes.jsonl" 2>&1 || { tail -25 "$r/axes.jsonl"; exit 1; }
          grep '"event": "partial_axis_summary"' "$r/axes.jsonl"
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: HEALTH-FINAL-D-AXES
          path: ${{ runner.temp }}/axes/


Artefakt-/deadline-kontroll46965149577, upprepad i46965498172 med begränsad historikhämtning:

name: HEALTH Final D evidence verification
on:
  push:
    branches: [audit/health-final-d-20261202]
    paths: ['.github/workflows/health-final-d-evidence.yml','health-final-d-audit/evidence.py','health-final-d-audit/deadline.py']
permissions:
  contents: read
  actions: read
jobs:
  verify:
    runs-on: ubuntu-24.04
    timeout-minutes: 12
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 5
      - run: |
          sudo apt-get update
          sudo apt-get install -y python3-pil libsdl2-2.0-0 libgl1
          sudo mkdir -p /workspace/.g5ar-env01/bin
          sudo chown "$USER" /workspace/.g5ar-env01/bin
          curl -fL https://github.com/JetSetIlly/Gopher2600/releases/download/v0.57.2/gopher2600_linux_amd64 -o /workspace/.g5ar-env01/bin/gopher2600
          chmod +x /workspace/.g5ar-env01/bin/gopher2600
          echo '801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da  /workspace/.g5ar-env01/bin/gopher2600' | sha256sum -c
      - name: Independently hash and inspect exact native evidence
        env:
          GH_TOKEN: ${{ github.token }}
        run: python3 health-final-d-audit/evidence.py
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: HEALTH-FINAL-D-VERIFIED-EVIDENCE
          path: |
            ${{ runner.temp }}/health-evidence/SUMMARY.json
            ${{ runner.temp }}/health-evidence/deadline911.jsonl
            ${{ runner.temp }}/health-evidence/HEALTH_FINAL_D_NATIVE_EVIDENCE.zip


## Native Stella-bilder

Sju faktiska PNG-bilder från den nya Stella-körningen är frysta i GitHub-katalogen stella. De är inte genererade illustrationer. Fulla SHA256-värden finns i Stella-jobbloggen och snapshotartefakten. Ljudet var avstängt i detta visuella röktest.
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_1.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_2.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_3.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_4.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_5.png
https://github.com/Odourman/let-me-out/blob/audit/health-final-d-20261202/health-final-d-audit/stella/let-me-out_6.png
