import clsx from "clsx";
import type { LucideIcon } from "lucide-react";
import Image from "next/image";

interface ArtSlotProps {
  icon: LucideIcon;
  eyebrow: string;
  title: string;
  description: string;
  className?: string;
  imageSrc?: string;
  imageSizes?: string;
}

export function ArtSlot({
  icon: Icon,
  eyebrow,
  title,
  description,
  className,
  imageSrc,
  imageSizes = "(min-width: 1280px) 28vw, (min-width: 768px) 42vw, 100vw",
}: ArtSlotProps) {
  return (
    <div
      className={clsx(
        "group relative overflow-hidden rounded-[1.75rem] border border-[rgba(24,21,26,0.18)] bg-[linear-gradient(135deg,rgba(255,255,255,0.92),rgba(245,234,214,0.82))] p-5 shadow-sm",
        className
      )}
    >
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(197,154,71,0.18),transparent_32%),radial-gradient(circle_at_bottom_left,rgba(129,59,44,0.1),transparent_30%)]" />

      {imageSrc ? (
        <>
          <div className="absolute inset-[0.85rem] overflow-hidden rounded-[1.45rem] border border-white/75 bg-[linear-gradient(145deg,rgba(255,251,245,0.96),rgba(239,228,210,0.82))] shadow-[inset_0_1px_0_rgba(255,255,255,0.75)]">
            <div className="absolute inset-0 bg-[radial-gradient(circle_at_top,rgba(255,255,255,0.52),transparent_42%),linear-gradient(180deg,rgba(129,59,44,0.07),transparent_45%,rgba(24,21,26,0.08))]" />
            <Image
              src={imageSrc}
              alt={title}
              fill
              sizes={imageSizes}
              className="object-cover transition duration-500 group-hover:scale-[1.05]"
            />
          </div>


        </>
      ) : (
        <div className="relative z-10 flex h-full flex-col justify-between gap-8">
          <div className="flex items-start justify-between gap-4">
            <div>
              <p className="text-[11px] font-semibold uppercase tracking-[0.3em] text-slate">{eyebrow}</p>
              <h3 className="mt-3 text-2xl leading-tight text-ink">{title}</h3>
            </div>
            <span className="flex h-11 w-11 items-center justify-center rounded-full border border-white/70 bg-white/70 text-brick shadow-sm">
              <Icon className="h-5 w-5" />
            </span>
          </div>
          <div className="rounded-[1.25rem] border border-white/70 bg-white/65 p-4 backdrop-blur-sm">
            <p className="text-sm leading-7 text-slate">{description}</p>
          </div>
        </div>
      )}

      {imageSrc ? <span className="sr-only">{description}</span> : null}
    </div>
  );
}
