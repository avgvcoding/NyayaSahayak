import { Landmark, LibraryBig, Scale, ScrollText } from "lucide-react";

import { ArtSlot } from "@/components/art-slot";

export function HeroArt() {
  return (
    <div className="relative overflow-hidden rounded-[2rem] border border-[color:var(--line)] bg-[linear-gradient(135deg,rgba(129,59,44,0.12),rgba(197,154,71,0.22),rgba(255,250,242,0.9))] p-4 shadow-card sm:p-5">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_left,rgba(255,255,255,0.55),transparent_35%),radial-gradient(circle_at_bottom_right,rgba(24,21,26,0.06),transparent_30%)]" />
      <div className="relative grid gap-4">
        <ArtSlot
          icon={Scale}
          eyebrow="Hero Image Slot"
          title="Primary landing illustration"
          description="Reserve this space for a wide 1536x1024 legal-tech hero image with Indian civic cues, archival paper textures, and refined courtroom symbolism."
          className="aspect-square w-full"
          imageSrc="/images/hero_illustration.png"
          imageSizes="(min-width: 1280px) 34vw, (min-width: 1024px) 42vw, 100vw"
        />
        <div className="grid gap-4 sm:grid-cols-2">
          <ArtSlot
            icon={Landmark}
            eyebrow="Secondary Slot"
            title="Civic detail artwork"
            description="Use this for a supporting illustration near legal rights, process explainers, or source-grounded trust elements."
            className="aspect-square w-full"
            imageSrc="/images/civic_detail.png"
            imageSizes="(min-width: 1280px) 15vw, (min-width: 640px) 25vw, 50vw"
          />
          <ArtSlot
            icon={ScrollText}
            eyebrow="Secondary Slot"
            title="Document motif artwork"
            description="Use this for drafted notices, petitions, complaint templates, or a paper-and-seal visual treatment."
            className="aspect-square w-full"
            imageSrc="/images/document_motif.png"
            imageSizes="(min-width: 1280px) 15vw, (min-width: 640px) 25vw, 50vw"
          />
        </div>

      </div>
    </div>
  );
}
