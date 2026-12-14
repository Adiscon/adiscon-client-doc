:orphan:

.. only:: (mwagent or rsyslog) and errata_preview

   .. _err-2026-034-json-property-names:

   ERR-2026-034: W3C field names may alter structured event output
   ===============================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   Field names from W3C log headers become event property names. JSON output
   writes these names without escaping, so a field name that contains JSON
   punctuation can change the structure of the output.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Unusual field names can make structured output unreadable or change metadata
   interpreted by receiving systems.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a File Monitor service reads W3C-format logs and events
   are written or forwarded as JSON.

   Workarounds
   -----------

   Restrict write access to monitored W3C files, use trusted field schemas with
   ordinary names, or temporarily use plain-text forwarding until a corrected
   build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
