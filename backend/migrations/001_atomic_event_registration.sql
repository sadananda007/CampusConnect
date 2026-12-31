-- Run once in the Supabase SQL Editor. Registration capacity is enforced while
-- holding a row lock on the event, so concurrent requests cannot overbook it.
create unique index if not exists registrations_user_event_unique
  on public.registrations (user_id, event_id);

create or replace function public.register_for_event(p_user_id uuid, p_event_id uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  event_row public.events%rowtype;
  registration_row public.registrations%rowtype;
  registered_count bigint;
begin
  select * into event_row from public.events where id = p_event_id for update;
  if not found then
    raise exception 'Event not found' using errcode = 'P0002';
  end if;
  if lower(coalesce(event_row.status::text, 'open')) in ('closed', 'cancelled', 'canceled', 'draft') then
    raise exception 'Registration is closed for this event' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.registrations where user_id = p_user_id and event_id = p_event_id) then
    raise exception 'Already registered for this event' using errcode = '23505';
  end if;
  select count(*) into registered_count from public.registrations where event_id = p_event_id;
  if event_row.capacity is not null and registered_count >= event_row.capacity then
    raise exception 'Event is at capacity' using errcode = 'P0001';
  end if;
  insert into public.registrations (user_id, event_id)
    values (p_user_id, p_event_id) returning * into registration_row;
  return to_jsonb(registration_row);
end;
$$;

-- The backend uses the publishable key, so permit calling this narrowly scoped
-- function even when direct table writes are blocked by row level security.
grant execute on function public.register_for_event(uuid, uuid) to anon, authenticated;

-- Let the backend cancel only the matching student's registration without
-- needing a broad DELETE policy on the registrations table.
create or replace function public.cancel_event_registration(
  p_registration_id uuid,
  p_user_id uuid
)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  registration_row public.registrations%rowtype;
begin
  delete from public.registrations
   where id = p_registration_id
     and user_id = p_user_id
   returning * into registration_row;

  if not found then
    return null;
  end if;

  return to_jsonb(registration_row);
end;
$$;

grant execute on function public.cancel_event_registration(uuid, uuid) to anon, authenticated;

-- Make the new RPC available to PostgREST without waiting for its cache cycle.
notify pgrst, 'reload schema';
