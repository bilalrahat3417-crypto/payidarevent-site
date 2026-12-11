-- Payidar Events — Supabase kurulumu
-- Supabase > SQL Editor > New query > bu dosyanın tamamını yapıştırın > Run

-- 1) Profiller (ekip üyeleri ve rolleri)
create table if not exists public.profiller (
  id uuid primary key references auth.users(id) on delete cascade,
  ad text,
  rol text not null default 'editor' check (rol in ('admin','editor')),
  created_at timestamptz not null default now()
);
alter table public.profiller enable row level security;

create or replace function public.yeni_kullanici() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiller (id, ad) values (new.id, coalesce(new.raw_user_meta_data->>'ad', split_part(new.email,'@',1)))
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists yeni_kullanici_tetik on auth.users;
create trigger yeni_kullanici_tetik after insert on auth.users for each row execute function public.yeni_kullanici();

create or replace function public.admin_mi() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profiller where id = auth.uid() and rol = 'admin');
$$;

drop policy if exists "kendi profilini gor" on public.profiller;
create policy "kendi profilini gor" on public.profiller for select using (id = auth.uid() or public.admin_mi());
drop policy if exists "admin profil yonetir" on public.profiller;
create policy "admin profil yonetir" on public.profiller for update using (public.admin_mi());

-- 2) Referanslar (blog)
create table if not exists public.referanslar (
  id uuid primary key default gen_random_uuid(),
  baslik text not null,
  kategori text not null check (kategori in ('aile','dugun','ozel','kurumsal')),
  tarih date,
  yer text,
  ozet text,
  icerik text,
  kapak_url text,
  gorseller text[] default '{}',
  durum text not null default 'beklemede' check (durum in ('taslak','beklemede','yayinda','reddedildi')),
  yazar_id uuid references auth.users(id) on delete set null default auth.uid(),
  created_at timestamptz not null default now()
);
create index if not exists referanslar_durum_tarih on public.referanslar (durum, tarih desc);
alter table public.referanslar enable row level security;

drop policy if exists "yayindakileri herkes gorur" on public.referanslar;
create policy "yayindakileri herkes gorur" on public.referanslar for select using (durum = 'yayinda' or yazar_id = auth.uid() or public.admin_mi());
drop policy if exists "ekip paylasim ekler" on public.referanslar;
create policy "ekip paylasim ekler" on public.referanslar for insert to authenticated
  with check (yazar_id = auth.uid() and (durum in ('beklemede','taslak') or public.admin_mi()));
drop policy if exists "admin gunceller" on public.referanslar;
create policy "admin gunceller" on public.referanslar for update using (public.admin_mi());
drop policy if exists "sahibi ya da admin siler" on public.referanslar;
create policy "sahibi ya da admin siler" on public.referanslar for delete using ((yazar_id = auth.uid() and durum <> 'yayinda') or public.admin_mi());

-- 3) Talepler (sitedeki tüm formlar)
-- Ana sayfa vitrini: yöneticinin "vitrinde göster" işaretlediği yayındaki paylaşımlar giriş alanında döner
alter table public.referanslar add column if not exists vitrin boolean not null default false;
create index if not exists referanslar_vitrin_idx on public.referanslar (vitrin, created_at desc) where durum = 'yayinda';

create table if not exists public.talepler (
  id uuid primary key default gen_random_uuid(),
  form_turu text not null,
  ad text, telefon text, eposta text, firma text,
  veri jsonb not null default '{}',
  sayfa text,
  kaynak jsonb default '{}',
  durum text not null default 'yeni',
  created_at timestamptz not null default now()
);
create index if not exists talepler_tarih on public.talepler (created_at desc);
alter table public.talepler enable row level security;

drop policy if exists "herkes talep birakir" on public.talepler;
create policy "herkes talep birakir" on public.talepler for insert to anon, authenticated
  with check (durum = 'yeni' and length(coalesce(telefon,'') || coalesce(eposta,'')) between 5 and 200 and pg_column_size(veri) < 20000);
drop policy if exists "admin talepleri gorur" on public.talepler;
create policy "admin talepleri gorur" on public.talepler for select using (public.admin_mi());
drop policy if exists "admin talep gunceller" on public.talepler;
create policy "admin talep gunceller" on public.talepler for update using (public.admin_mi());

-- 4) Görsel deposu
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('referanslar','referanslar', true, 5242880, array['image/webp','image/jpeg','image/png'])
on conflict (id) do nothing;

drop policy if exists "ekip kendi klasorune yukler" on storage.objects;
create policy "ekip kendi klasorune yukler" on storage.objects for insert to authenticated
  with check (bucket_id = 'referanslar' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "ekip kendi gorselini siler" on storage.objects;
create policy "ekip kendi gorselini siler" on storage.objects for delete to authenticated
  using (bucket_id = 'referanslar' and ((storage.foldername(name))[1] = auth.uid()::text or public.admin_mi()));

-- 5) Kendinizi yönetici yapın (e-postayı kendi adresinizle değiştirin; kullanıcıyı önce Authentication > Users'tan ekleyin)
-- update public.profiller set rol = 'admin', ad = 'Bilal Rahat' where id = (select id from auth.users where email = 'YONETICI-EPOSTANIZ@ornek.com');
