# ReVeal Stage 1 Candidates — Batch 06/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_4145_11304
- **IDs**: `reveal:train:4145` -> `reveal:train:11304` | **func**: `eqjoinsel_inner` | **project**: `debian` | **sim**: 0.9792 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:4145
+++ reveal:train:11304
@@ -2,10 +2,11 @@
  double selec ;
  double nd1 ;
  double nd2 ;
  bool isdefault1 ;
  bool isdefault2 ;
+ Oid opfuncoid ;
  Form_pg_statistic stats1 = NULL ;
  Form_pg_statistic stats2 = NULL ;
  bool have_mcvs1 = false ;
  Datum * values1 = NULL ;
  int nvalues1 = 0 ;
@@ -16,27 +17,28 @@
  int nvalues2 = 0 ;
  float4 * numbers2 = NULL ;
  int nnumbers2 = 0 ;
  nd1 = get_variable_numdistinct ( vardata1 , & isdefault1 ) ;
  nd2 = get_variable_numdistinct ( vardata2 , & isdefault2 ) ;
+ opfuncoid = get_opcode ( operator ) ;
  if ( HeapTupleIsValid ( vardata1 -> statsTuple ) ) {
  stats1 = ( Form_pg_statistic ) GETSTRUCT ( vardata1 -> statsTuple ) ;
- have_mcvs1 = get_attstatsslot ( vardata1 -> statsTuple , vardata1 -> atttype , vardata1 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values1 , & nvalues1 , & numbers1 , & nnumbers1 ) ;
+ if ( statistic_proc_security_check ( vardata1 , opfuncoid ) ) have_mcvs1 = get_attstatsslot ( vardata1 -> statsTuple , vardata1 -> atttype , vardata1 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values1 , & nvalues1 , & numbers1 , & nnumbers1 ) ;
  }
  if ( HeapTupleIsValid ( vardata2 -> statsTuple ) ) {
  stats2 = ( Form_pg_statistic ) GETSTRUCT ( vardata2 -> statsTuple ) ;
- have_mcvs2 = get_attstatsslot ( vardata2 -> statsTuple , vardata2 -> atttype , vardata2 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values2 , & nvalues2 , & numbers2 , & nnumbers2 ) ;
+ if ( statistic_proc_security_check ( vardata2 , opfuncoid ) ) have_mcvs2 = get_attstatsslot ( vardata2 -> statsTuple , vardata2 -> atttype , vardata2 -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values2 , & nvalues2 , & numbers2 , & nnumbers2 ) ;
  }
  if ( have_mcvs1 && have_mcvs2 ) {
  FmgrInfo eqproc ;
  bool * hasmatch1 ;
  bool * hasmatch2 ;
  double nullfrac1 = stats1 -> stanullfrac ;
  double nullfrac2 = stats2 -> stanullfrac ;
  double matchprodfreq , matchfreq1 , matchfreq2 , unmatchfreq1 , unmatchfreq2 , otherfreq1 , otherfreq2 , totalsel1 , totalsel2 ;
  int i , nmatches ;
- fmgr_info ( get_opcode ( operator ) , & eqproc ) ;
+ fmgr_info ( opfuncoid , & eqproc ) ;
  hasmatch1 = ( bool * ) palloc0 ( nvalues1 * sizeof ( bool ) ) ;
  hasmatch2 = ( bool * ) palloc0 ( nvalues2 * sizeof ( bool ) ) ;
  matchprodfreq = 0.0 ;
  nmatches = 0 ;
  for ( i = 0 ;
```

## reveal_clean_4194_13794
- **IDs**: `reveal:train:4194` -> `reveal:train:13794` | **func**: `vorbis_decode_frame` | **project**: `debian` | **sim**: 0.9968 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4194
+++ reveal:train:13794
@@ -6,11 +6,11 @@
  GetBitContext * gb = & vc -> gb ;
  float * channel_ptrs [ 255 ] ;
  int i , len , ret ;
  av_dlog ( NULL , "packet length %d \n" , buf_size ) ;
  frame -> nb_samples = vc -> blocksize [ 1 ] / 2 ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  if ( vc -> audio_channels > 8 ) {
  for ( i = 0 ;
```

## reveal_clean_4198_11272
- **IDs**: `reveal:train:4198` -> `reveal:train:11272` | **func**: `kadm5_modify_policy_internal` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:4198
+++ reveal:train:11272
@@ -49,11 +49,10 @@
  krb5_db_free_policy ( handle -> context , p ) ;
  return KADM5_BAD_HISTORY ;
  }
  p -> pw_history_num = entry -> pw_history_num ;
  }
- if ( ( mask & KADM5_REF_COUNT ) ) p -> policy_refcnt = entry -> policy_refcnt ;
  if ( handle -> api_version >= KADM5_API_VERSION_3 ) {
  if ( ( mask & KADM5_PW_MAX_FAILURE ) ) p -> pw_max_fail = entry -> pw_max_fail ;
  if ( ( mask & KADM5_PW_FAILURE_COUNT_INTERVAL ) ) p -> pw_failcnt_interval = entry -> pw_failcnt_interval ;
  if ( ( mask & KADM5_PW_LOCKOUT_DURATION ) ) p -> pw_lockout_duration = entry -> pw_lockout_duration ;
  }
```

## reveal_clean_4237_11534
- **IDs**: `reveal:train:4237` -> `reveal:train:11534` | **func**: `mode` | **project**: `debian` | **sim**: 0.9983 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4237
+++ reveal:train:11534
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
```

## reveal_clean_4251_443
- **IDs**: `reveal:train:4251` -> `reveal:train:443` | **func**: `vapic_write` | **project**: `debian` | **sim**: 0.9435 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:4251
+++ reveal:train:443
@@ -1,10 +1,12 @@
 static void vapic_write ( void * opaque , hwaddr addr , uint64_t data , unsigned int size ) {
- CPUX86State * env = cpu_single_env ;
+ CPUState * cs = current_cpu ;
+ X86CPU * cpu = X86_CPU ( cs ) ;
+ CPUX86State * env = & cpu -> env ;
  hwaddr rom_paddr ;
  VAPICROMState * s = opaque ;
- cpu_synchronize_state ( CPU ( x86_env_get_cpu ( env ) ) ) ;
+ cpu_synchronize_state ( cs ) ;
  switch ( size ) {
  case 2 : if ( s -> state == VAPIC_INACTIVE ) {
  rom_paddr = ( env -> segs [ R_CS ] . base + env -> eip ) & ROM_BLOCK_MASK ;
  s -> rom_state_paddr = rom_paddr + data ;
  s -> state = VAPIC_STANDBY ;
```

## reveal_clean_4336_14846
- **IDs**: `reveal:train:4336` -> `reveal:train:14846` | **func**: `dissect_q931_number_ie` | **project**: `debian` | **sim**: 0.9902 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void dissect_q931_number_ie ( tvbuff_t * tvb , int offset , int len , proto_tree * tree , int hfindex , e164_info_t e164_info )`
- **after_sig**: `static void dissect_q931_number_ie ( tvbuff_t * tvb , int offset , int len , proto_tree * tree , int hfindex , e164_info_t e164_info , q931_packet_info * q931_pi )`
```diff
--- reveal:train:4336
+++ reveal:train:14846
@@ -1,6 +1,6 @@
-static void dissect_q931_number_ie ( tvbuff_t * tvb , int offset , int len , proto_tree * tree , int hfindex , e164_info_t e164_info ) {
+static void dissect_q931_number_ie ( tvbuff_t * tvb , int offset , int len , proto_tree * tree , int hfindex , e164_info_t e164_info , q931_packet_info * q931_pi ) {
  guint8 octet ;
  gint number_plan ;
  if ( len == 0 ) return ;
  octet = tvb_get_guint8 ( tvb , offset ) ;
  number_plan = octet & 0x0f ;
@@ -33,8 +33,8 @@
  e164_info . E164_number_str = tvb_get_string_enc ( wmem_packet_scope ( ) , tvb , offset , len , ENC_ASCII | ENC_NA ) ;
  e164_info . E164_number_length = len ;
  dissect_e164_number ( tvb , tree , offset , len , e164_info ) ;
  }
  }
- if ( e164_info . e164_number_type == CALLING_PARTY_NUMBER && have_valid_q931_pi ) q931_pi -> calling_number = tvb_get_string_enc ( wmem_packet_scope ( ) , tvb , offset , len , ENC_ASCII | ENC_NA ) ;
- if ( e164_info . e164_number_type == CALLED_PARTY_NUMBER && have_valid_q931_pi ) q931_pi -> called_number = tvb_get_string_enc ( wmem_packet_scope ( ) , tvb , offset , len , ENC_ASCII | ENC_NA ) ;
+ if ( e164_info . e164_number_type == CALLING_PARTY_NUMBER && q931_pi ) q931_pi -> calling_number = tvb_get_string_enc ( wmem_packet_scope ( ) , tvb , offset , len , ENC_ASCII | ENC_NA ) ;
+ if ( e164_info . e164_number_type == CALLED_PARTY_NUMBER && q931_pi ) q931_pi -> called_number = tvb_get_string_enc ( wmem_packet_scope ( ) , tvb , offset , len , ENC_ASCII | ENC_NA ) ;
  }
```

## reveal_clean_4374_7699
- **IDs**: `reveal:train:4374` -> `reveal:train:7699` | **func**: `hb_shape_plan_execute` | **project**: `chrome` | **sim**: 0.9861 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:4374
+++ reveal:train:7699
@@ -1,8 +1,8 @@
 hb_bool_t hb_shape_plan_execute ( hb_shape_plan_t * shape_plan , hb_font_t * font , hb_buffer_t * buffer , const hb_feature_t * features , unsigned int num_features ) {
  DEBUG_MSG_FUNC ( SHAPE_PLAN , shape_plan , "num_features=%d shaper_func=%p" , num_features , shape_plan -> shaper_func ) ;
- if ( unlikely ( hb_object_is_inert ( shape_plan ) || hb_object_is_inert ( font ) || hb_object_is_inert ( buffer ) ) ) return false ;
+ if ( unlikely ( hb_object_is_inert ( shape_plan ) || hb_object_is_inert ( buffer ) ) ) return false ;
  assert ( shape_plan -> face_unsafe == font -> face ) ;
  assert ( hb_segment_properties_equal ( & shape_plan -> props , & buffer -> props ) ) ;
  # define HB_SHAPER_EXECUTE ( shaper ) HB_STMT_START {
  return HB_SHAPER_DATA ( shaper , shape_plan ) && hb_ ## shaper ## _shaper_font_data_ensure ( font ) && _hb_ ## shaper ## _shape ( shape_plan , font , buffer , features , num_features ) ;
  }
```

## reveal_clean_4394_10453
- **IDs**: `reveal:train:4394` -> `reveal:train:10453` | **func**: `shorten_decode_frame` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4394
+++ reveal:train:10453
@@ -125,11 +125,11 @@
  i ++ ) s -> decoded [ channel ] [ i ] = s -> decoded [ channel ] [ i + s -> blocksize ] ;
  fix_bitshift ( s , s -> decoded [ channel ] ) ;
  s -> cur_chan ++ ;
  if ( s -> cur_chan == s -> channels ) {
  frame -> nb_samples = s -> blocksize ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  output_buffer ( ( int16_t * * ) frame -> extended_data , s -> channels , s -> blocksize , s -> decoded ) ;
  * got_frame_ptr = 1 ;
```

## reveal_clean_4437_11443
- **IDs**: `reveal:train:4437` -> `reveal:train:11443` | **func**: `ipvideo_decode_block_opcode_0x5` | **project**: `debian` | **sim**: 0.9457 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x5 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x5 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:4437
+++ reveal:train:11443
@@ -1,7 +1,7 @@
-static int ipvideo_decode_block_opcode_0x5 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x5 ( IpvideoContext * s , AVFrame * frame ) {
  signed char x , y ;
  x = bytestream2_get_byte ( & s -> stream_ptr ) ;
  y = bytestream2_get_byte ( & s -> stream_ptr ) ;
  av_dlog ( NULL , " motion bytes = %d, %d\n" , x , y ) ;
- return copy_from ( s , & s -> last_frame , x , y ) ;
+ return copy_from ( s , s -> last_frame , frame , x , y ) ;
  }
```

## reveal_clean_4441_12521
- **IDs**: `reveal:train:4441` -> `reveal:train:12521` | **func**: `xmlrpc_char_encode` | **project**: `debian` | **sim**: 0.9786 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:4441
+++ reveal:train:12521
@@ -35,7 +35,8 @@
  }
  else {
  s -> append_char ( s , c ) ;
  }
  }
- memcpy ( outbuffer , s -> str , XMLRPC_BUFSIZE ) ;
+ s -> append_char ( s , 0 ) ;
+ strncpy ( outbuffer , s -> str , XMLRPC_BUFSIZE ) ;
  }
```

## reveal_clean_4445_5659
- **IDs**: `reveal:train:4445` -> `reveal:train:5659` | **func**: `jbig2_decode_generic_mmr` | **project**: `debian` | **sim**: 0.9856 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:4445
+++ reveal:train:5659
@@ -1,11 +1,11 @@
 int jbig2_decode_generic_mmr ( Jbig2Ctx * ctx , Jbig2Segment * segment , const Jbig2GenericRegionParams * params , const byte * data , size_t size , Jbig2Image * image ) {
  Jbig2MmrCtx mmr ;
- const int rowstride = image -> stride ;
+ const uint32_t rowstride = image -> stride ;
  byte * dst = image -> data ;
  byte * ref = NULL ;
- int y ;
+ uint32_t y ;
  int code = 0 ;
  jbig2_decode_mmr_init ( & mmr , image -> width , image -> height , data , size ) ;
  for ( y = 0 ;
  y < image -> height ;
  y ++ ) {
```

## reveal_clean_4508_13368
- **IDs**: `reveal:train:4508` -> `reveal:train:13368` | **func**: `encode_thread` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4508
+++ reveal:train:13368
@@ -187,12 +187,12 @@
  s -> mv_type = MV_TYPE_8X8 ;
  s -> mb_intra = 0 ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
- s -> mv [ 0 ] [ i ] [ 0 ] = s -> current_picture . f . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 0 ] ;
- s -> mv [ 0 ] [ i ] [ 1 ] = s -> current_picture . f . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 1 ] ;
+ s -> mv [ 0 ] [ i ] [ 0 ] = s -> current_picture . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 0 ] ;
+ s -> mv [ 0 ] [ i ] [ 1 ] = s -> current_picture . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 1 ] ;
  }
  encode_mb_hq ( s , & backup_s , & best_s , CANDIDATE_MB_TYPE_INTER4V , pb , pb2 , tex_pb , & dmin , & next_block , 0 , 0 ) ;
  }
  if ( mb_type & CANDIDATE_MB_TYPE_FORWARD ) {
  s -> mv_dir = MV_DIR_FORWARD ;
@@ -365,11 +365,11 @@
  s -> skipdct = 1 ;
  encode_mb_hq ( s , & backup_s , & best_s , CANDIDATE_MB_TYPE_INTER , pb , pb2 , tex_pb , & dmin , & next_block , mx , my ) ;
  s -> skipdct = 0 ;
  }
  }
- s -> current_picture . f . qscale_table [ xy ] = best_s . qscale ;
+ s -> current_picture . qscale_table [ xy ] = best_s . qscale ;
  copy_context_after_encode ( s , & best_s , - 1 ) ;
  pb_bits_count = put_bits_count ( & s -> pb ) ;
  flush_put_bits ( & s -> pb ) ;
  avpriv_copy_bits ( & backup_s . pb , bit_buf [ next_block ^ 1 ] , pb_bits_count ) ;
  s -> pb = backup_s . pb ;
@@ -421,12 +421,12 @@
  s -> mv_type = MV_TYPE_8X8 ;
  s -> mb_intra = 0 ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
- s -> mv [ 0 ] [ i ] [ 0 ] = s -> current_picture . f . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 0 ] ;
- s -> mv [ 0 ] [ i ] [ 1 ] = s -> current_picture . f . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 1 ] ;
+ s -> mv [ 0 ] [ i ] [ 0 ] = s -> current_picture . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 0 ] ;
+ s -> mv [ 0 ] [ i ] [ 1 ] = s -> current_picture . motion_val [ 0 ] [ s -> block_index [ i ] ] [ 1 ] ;
  }
  break ;
  case CANDIDATE_MB_TYPE_DIRECT : if ( CONFIG_MPEG4_ENCODER ) {
  s -> mv_dir = MV_DIR_FORWARD | MV_DIR_BACKWARD | MV_DIRECT ;
  s -> mb_intra = 0 ;
```

## reveal_clean_4520_5032
- **IDs**: `reveal:train:4520` -> `reveal:train:5032` | **func**: `decode_picture_header` | **project**: `debian` | **sim**: 0.9921 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:4520
+++ reveal:train:5032
@@ -20,11 +20,11 @@
  return AVERROR_INVALIDDATA ;
  }
  ctx -> slice_width_factor = slice_width_factor ;
  ctx -> slice_height_factor = slice_height_factor ;
  ctx -> num_x_mbs = ( avctx -> width + 15 ) >> 4 ;
- ctx -> num_y_mbs = ( avctx -> height + ( 1 << ( 4 + ctx -> picture . interlaced_frame ) ) - 1 ) >> ( 4 + ctx -> picture . interlaced_frame ) ;
+ ctx -> num_y_mbs = ( avctx -> height + ( 1 << ( 4 + ctx -> frame -> interlaced_frame ) ) - 1 ) >> ( 4 + ctx -> frame -> interlaced_frame ) ;
  remainder = ctx -> num_x_mbs & ( ( 1 << slice_width_factor ) - 1 ) ;
  num_x_slices = ( ctx -> num_x_mbs >> slice_width_factor ) + ( remainder & 1 ) + ( ( remainder >> 1 ) & 1 ) + ( ( remainder >> 2 ) & 1 ) ;
  num_slices = num_x_slices * ctx -> num_y_mbs ;
  if ( num_slices != AV_RB16 ( buf + 5 ) ) {
  av_log ( avctx , AV_LOG_ERROR , "invalid number of slices\n" ) ;
```

## reveal_clean_4538_5267
- **IDs**: `reveal:train:4538` -> `reveal:train:5267` | **func**: `parse_CNodeRestriction` | **project**: `debian` | **sim**: 0.9855 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CNodeRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CNodeRestriction * v , const char * fmt , ... )`
- **after_sig**: `static int parse_CNodeRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CNodeRestriction * v , const char `
```diff
--- reveal:train:4538
+++ reveal:train:5267
@@ -1,6 +1,6 @@
-static int parse_CNodeRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CNodeRestriction * v , const char * fmt , ... ) {
+static int parse_CNodeRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CNodeRestriction * v , const char * fmt , ... ) {
  proto_tree * tree ;
  proto_item * item ;
  unsigned i ;
  const char * txt ;
  va_list ap ;
@@ -14,11 +14,11 @@
  for ( i = 0 ;
  i < v -> cNode ;
  i ++ ) {
  struct CRestriction r ;
  ZERO_STRUCT ( r ) ;
- offset = parse_CRestriction ( tvb , offset , tree , pad_tree , & r , "paNode[%u]" , i ) ;
+ offset = parse_CRestriction ( tvb , pinfo , offset , tree , pad_tree , & r , "paNode[%u]" , i ) ;
  offset = parse_padding ( tvb , offset , 4 , tree , "padding_paNode[%u]" , i ) ;
  }
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_4572_8168
- **IDs**: `reveal:train:4572` -> `reveal:train:8168` | **func**: `ExecEvalCase` | **project**: `debian` | **sim**: 0.9484 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:4572
+++ reveal:train:8168
@@ -5,17 +5,20 @@
  bool save_isNull ;
  if ( isDone ) * isDone = ExprSingleResult ;
  save_datum = econtext -> caseValue_datum ;
  save_isNull = econtext -> caseValue_isNull ;
  if ( caseExpr -> arg ) {
- econtext -> caseValue_datum = ExecEvalExpr ( caseExpr -> arg , econtext , & econtext -> caseValue_isNull , NULL ) ;
+ bool arg_isNull ;
+ econtext -> caseValue_datum = ExecEvalExpr ( caseExpr -> arg , econtext , & arg_isNull , NULL ) ;
+ econtext -> caseValue_isNull = arg_isNull ;
  }
  foreach ( clause , clauses ) {
  CaseWhenState * wclause = lfirst ( clause ) ;
  Datum clause_value ;
- clause_value = ExecEvalExpr ( wclause -> expr , econtext , isNull , NULL ) ;
- if ( DatumGetBool ( clause_value ) && ! * isNull ) {
+ bool clause_isNull ;
+ clause_value = ExecEvalExpr ( wclause -> expr , econtext , & clause_isNull , NULL ) ;
+ if ( DatumGetBool ( clause_value ) && ! clause_isNull ) {
  econtext -> caseValue_datum = save_datum ;
  econtext -> caseValue_isNull = save_isNull ;
  return ExecEvalExpr ( wclause -> result , econtext , isNull , isDone ) ;
  }
  }
```

## reveal_clean_4573_16055
- **IDs**: `reveal:train:4573` -> `reveal:train:16055` | **func**: `wma_decode_superframe` | **project**: `debian` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4573
+++ reveal:train:16055
@@ -24,11 +24,11 @@
  }
  else {
  nb_frames = 1 ;
  }
  frame -> nb_samples = nb_frames * s -> frame_len ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( float * * ) frame -> extended_data ;
  samples_offset = 0 ;
```

## reveal_clean_4600_13779
- **IDs**: `reveal:train:4600` -> `reveal:train:13779` | **func**: `ans_key_h` | **project**: `debian` | **sim**: 0.9839 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4600
+++ reveal:train:13779
@@ -60,10 +60,14 @@
  logger ( LOG_ERR , "Node %s (%s) uses wrong keylength!" , from -> name , from -> hostname ) ;
  return true ;
  }
  }
  else {
+ if ( from -> outkeylength != 1 ) {
+ logger ( LOG_ERR , "Node %s (%s) uses wrong keylength!" , from -> name , from -> hostname ) ;
+ return true ;
+ }
  from -> outcipher = NULL ;
  }
  from -> outmaclength = maclength ;
  if ( digest ) {
  from -> outdigest = EVP_get_digestbynid ( digest ) ;
```

## reveal_clean_4625_15301
- **IDs**: `reveal:train:4625` -> `reveal:train:15301` | **func**: `ucnv_ASCIIFromUTF8` | **project**: `chrome` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void ucnv_ASCIIFromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV ucnv_ASCIIFromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:4625
+++ reveal:train:15301
@@ -1,6 +1,6 @@
-static void ucnv_ASCIIFromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV ucnv_ASCIIFromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
  const uint8_t * source , * sourceLimit ;
  uint8_t * target ;
  int32_t targetCapacity , length ;
  uint8_t c ;
  if ( pToUArgs -> converter -> toUnicodeStatus != 0 ) {
```

## reveal_clean_4655_8281
- **IDs**: `reveal:train:4655` -> `reveal:train:8281` | **func**: `activate_desktop_file` | **project**: `debian` | **sim**: 0.9267 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:4655
+++ reveal:train:8281
@@ -15,16 +15,15 @@
  primary = _ ( "Untrusted application launcher" ) ;
  display_name = nautilus_file_get_display_name ( file ) ;
  secondary = g_strdup_printf ( _ ( "The application launcher “%s” has not been marked as trusted. " "If you do not know the source of this file, launching it may be unsafe." ) , display_name ) ;
  dialog = gtk_message_dialog_new ( parameters -> parent_window , 0 , GTK_MESSAGE_WARNING , GTK_BUTTONS_NONE , NULL ) ;
  g_object_set ( dialog , "text" , primary , "secondary-text" , secondary , NULL ) ;
- gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "_Launch Anyway" ) , RESPONSE_RUN ) ;
- if ( nautilus_file_can_set_permissions ( file ) ) {
- gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "Mark as _Trusted" ) , RESPONSE_MARK_TRUSTED ) ;
- }
  gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "_Cancel" ) , GTK_RESPONSE_CANCEL ) ;
  gtk_dialog_set_default_response ( GTK_DIALOG ( dialog ) , GTK_RESPONSE_CANCEL ) ;
+ if ( nautilus_file_can_set_permissions ( file ) ) {
+ gtk_dialog_add_button ( GTK_DIALOG ( dialog ) , _ ( "Trust and _Launch" ) , GTK_RESPONSE_OK ) ;
+ }
  g_signal_connect ( dialog , "response" , G_CALLBACK ( untrusted_launcher_response_callback ) , parameters_desktop ) ;
  gtk_widget_show ( dialog ) ;
  g_free ( display_name ) ;
  g_free ( secondary ) ;
  return ;
```

## reveal_clean_4663_16272
- **IDs**: `reveal:train:4663` -> `reveal:train:16272` | **func**: `_UTF16BEFromUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF16BEFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF16BEFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:4663
+++ reveal:train:16272
@@ -1,6 +1,6 @@
-static void _UTF16BEFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF16BEFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const UChar * source ;
  char * target ;
  int32_t * offsets ;
  uint32_t targetCapacity , length , sourceIndex ;
```

## reveal_clean_4681_802
- **IDs**: `reveal:train:4681` -> `reveal:train:802` | **func**: `vp9_rc_init` | **project**: `chrome` | **sim**: 0.9931 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4681
+++ reveal:train:802
@@ -28,11 +28,11 @@
  rc -> frames_till_gf_update_due = 0 ;
  rc -> ni_av_qi = oxcf -> worst_allowed_q ;
  rc -> ni_tot_qi = 0 ;
  rc -> ni_frames = 0 ;
  rc -> tot_q = 0.0 ;
- rc -> avg_q = vp9_convert_qindex_to_q ( oxcf -> worst_allowed_q ) ;
+ rc -> avg_q = vp9_convert_qindex_to_q ( oxcf -> worst_allowed_q , oxcf -> bit_depth ) ;
  for ( i = 0 ;
  i < RATE_FACTOR_LEVELS ;
  ++ i ) {
  rc -> rate_correction_factors [ i ] = 1.0 ;
  }
```

## reveal_clean_4695_9909
- **IDs**: `reveal:train:4695` -> `reveal:train:9909` | **func**: `ra288_decode_frame` | **project**: `debian` | **sim**: 0.9969 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4695
+++ reveal:train:9909
@@ -9,11 +9,11 @@
  if ( buf_size < avctx -> block_align ) {
  av_log ( avctx , AV_LOG_ERROR , "Error! Input buffer is too small [%d<%d]\n" , buf_size , avctx -> block_align ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = RA288_BLOCK_SIZE * RA288_BLOCKS_PER_FRAME ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  out = ( float * ) frame -> data [ 0 ] ;
  init_get_bits ( & gb , buf , avctx -> block_align * 8 ) ;
```

## reveal_clean_4711_2888
- **IDs**: `reveal:train:4711` -> `reveal:train:2888` | **func**: `optimize_b` | **project**: `chrome` | **sim**: 0.9977 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:4711
+++ reveal:train:2888
@@ -1,16 +1,16 @@
 static int optimize_b ( MACROBLOCK * mb , int plane , int block , TX_SIZE tx_size , int ctx ) {
  MACROBLOCKD * const xd = & mb -> e_mbd ;
  struct macroblock_plane * const p = & mb -> plane [ plane ] ;
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- const int ref = is_inter_block ( & xd -> mi [ 0 ] -> mbmi ) ;
+ const int ref = is_inter_block ( & xd -> mi [ 0 ] . src_mi -> mbmi ) ;
  vp9_token_state tokens [ 1025 ] [ 2 ] ;
  unsigned best_index [ 1025 ] [ 2 ] ;
  uint8_t token_cache [ 1024 ] ;
- const int16_t * const coeff = BLOCK_OFFSET ( mb -> plane [ plane ] . coeff , block ) ;
- int16_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ const tran_low_t * const coeff = BLOCK_OFFSET ( mb -> plane [ plane ] . coeff , block ) ;
+ tran_low_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  const int eob = p -> eobs [ block ] ;
  const PLANE_TYPE type = pd -> plane_type ;
  const int default_eob = 16 << ( tx_size << 1 ) ;
  const int mul = 1 + ( tx_size == TX_32X32 ) ;
  const int16_t * dequant_ptr = pd -> dequant ;
```

## reveal_clean_4754_17226
- **IDs**: `reveal:train:4754` -> `reveal:train:17226` | **func**: `_appendLDMLExtensionAsKeywords` | **project**: `chrome` | **sim**: 0.9975 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (cast_added)
```diff
--- reveal:train:4754
+++ reveal:train:17226
@@ -133,11 +133,11 @@
  if ( emitKeyword ) {
  const char * pKey = NULL ;
  const char * pType = NULL ;
  char bcpKeyBuf [ 9 ] ;
  U_ASSERT ( pBcpKey != NULL ) ;
- if ( bcpKeyLen >= sizeof ( bcpKeyBuf ) ) {
+ if ( bcpKeyLen >= ( int32_t ) sizeof ( bcpKeyBuf ) ) {
  * status = U_ILLEGAL_ARGUMENT_ERROR ;
  goto cleanup ;
  }
  uprv_strncpy ( bcpKeyBuf , pBcpKey , bcpKeyLen ) ;
  bcpKeyBuf [ bcpKeyLen ] = 0 ;
@@ -160,11 +160,11 @@
  goto cleanup ;
  }
  }
  if ( pBcpType ) {
  char bcpTypeBuf [ 128 ] ;
- if ( bcpTypeLen >= sizeof ( bcpTypeBuf ) ) {
+ if ( bcpTypeLen >= ( int32_t ) sizeof ( bcpTypeBuf ) ) {
  * status = U_ILLEGAL_ARGUMENT_ERROR ;
  goto cleanup ;
  }
  uprv_strncpy ( bcpTypeBuf , pBcpType , bcpTypeLen ) ;
  bcpTypeBuf [ bcpTypeLen ] = 0 ;
```

## reveal_clean_4783_9675
- **IDs**: `reveal:train:4783` -> `reveal:train:9675` | **func**: `cook_decode_frame` | **project**: `debian` | **sim**: 0.9978 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:4783
+++ reveal:train:9675
@@ -8,11 +8,11 @@
  int offset = 0 ;
  int chidx = 0 ;
  if ( buf_size < avctx -> block_align ) return buf_size ;
  if ( q -> discarded_packets >= 2 ) {
  frame -> nb_samples = q -> samples_per_channel ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( float * * ) frame -> extended_data ;
  }
```

## reveal_clean_4825_3872
- **IDs**: `reveal:train:4825` -> `reveal:train:3872` | **func**: `compress_bidder_init` | **project**: `debian` | **sim**: 0.9497 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4825
+++ reveal:train:3872
@@ -20,10 +20,14 @@
  self -> skip = NULL ;
  self -> close = compress_filter_close ;
  ( void ) getbits ( self , 8 ) ;
  ( void ) getbits ( self , 8 ) ;
  code = getbits ( self , 8 ) ;
+ if ( ( code & 0x1f ) > 16 ) {
+ archive_set_error ( & self -> archive -> archive , - 1 , "Invalid compressed data" ) ;
+ return ( ARCHIVE_FATAL ) ;
+ }
  state -> maxcode_bits = code & 0x1f ;
  state -> maxcode = ( 1 << state -> maxcode_bits ) ;
  state -> use_reset_code = code & 0x80 ;
  state -> free_ent = 256 ;
  state -> stackp = state -> stack ;
```

## reveal_clean_4827_4814
- **IDs**: `reveal:train:4827` -> `reveal:train:4814` | **func**: `ztype` | **project**: `debian` | **sim**: 0.9347 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:4827
+++ reveal:train:4814
@@ -4,11 +4,11 @@
  int code = array_get ( imemory , op , ( long ) r_btype ( op - 1 ) , & tnref ) ;
  if ( code < 0 ) return code ;
  if ( ! r_has_type ( & tnref , t_name ) ) {
  check_op ( 2 ) ;
  {
- if ( op [ - 1 ] . value . pstruct != 0x00 ) {
+ if ( ( r_has_type ( & op [ - 1 ] , t_struct ) || r_has_type ( & op [ - 1 ] , t_astruct ) ) && op [ - 1 ] . value . pstruct != 0x00 ) {
  const char * sname = gs_struct_type_name_string ( gs_object_type ( imemory , op [ - 1 ] . value . pstruct ) ) ;
  int code = name_ref ( imemory , ( const byte * ) sname , strlen ( sname ) , ( ref * ) ( op - 1 ) , 0 ) ;
  if ( code < 0 ) return code ;
  }
  else return_error ( gs_error_stackunderflow ) ;
```

## reveal_clean_4860_8941
- **IDs**: `reveal:train:4860` -> `reveal:train:8941` | **func**: `vp9_predict_intra_block` | **project**: `chrome` | **sim**: 0.8602 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:4860
+++ reveal:train:8941
@@ -5,7 +5,11 @@
  const int have_left = ( block_idx & wmask ) || xd -> left_available ;
  const int have_right = ( ( block_idx & wmask ) != wmask ) ;
  const int x = aoff * 4 ;
  const int y = loff * 4 ;
  assert ( bwl >= 0 ) ;
- build_intra_predictors ( xd , ref , ref_stride , dst , dst_stride , mode , tx_size , have_top , have_left , have_right , x , y , plane ) ;
+ # if CONFIG_VP9_HIGHBITDEPTH if ( xd -> cur_buf -> flags & YV12_FLAG_HIGHBITDEPTH ) {
+ build_intra_predictors_high ( xd , ref , ref_stride , dst , dst_stride , mode , tx_size , have_top , have_left , have_right , x , y , plane , xd -> bd ) ;
+ return ;
  }
+ # endif build_intra_predictors ( xd , ref , ref_stride , dst , dst_stride , mode , tx_size , have_top , have_left , have_right , x , y , plane ) ;
+ }
```

## reveal_clean_4862_6354
- **IDs**: `reveal:train:4862` -> `reveal:train:6354` | **func**: `run_on_cpu` | **project**: `debian` | **sim**: 0.9635 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:4862
+++ reveal:train:6354
@@ -15,10 +15,10 @@
  cpu -> queued_work_last = & wi ;
  wi . next = NULL ;
  wi . done = false ;
  qemu_cpu_kick ( cpu ) ;
  while ( ! wi . done ) {
- CPUArchState * self_env = cpu_single_env ;
+ CPUState * self_cpu = current_cpu ;
  qemu_cond_wait ( & qemu_work_cond , & qemu_global_mutex ) ;
- cpu_single_env = self_env ;
+ current_cpu = self_cpu ;
  }
  }
```

## reveal_clean_4878_17988
- **IDs**: `reveal:train:4878` -> `reveal:train:17988` | **func**: `u_printf_char_handler` | **project**: `chrome` | **sim**: 0.9785 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:4878
+++ reveal:train:17988
@@ -1,6 +1,7 @@
 static int32_t u_printf_char_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  UChar s [ U16_MAX_LENGTH + 1 ] ;
  int32_t len = 1 , written ;
  unsigned char arg = ( unsigned char ) ( args [ 0 ] . int64Value ) ;
  ufmt_defaultCPToUnicode ( ( const char * ) & arg , 2 , s , UPRV_LENGTHOF ( s ) ) ;
  if ( arg != 0 ) {
```

## reveal_clean_4919_14963
- **IDs**: `reveal:train:4919` -> `reveal:train:14963` | **func**: `ossl_cipher_set_key` | **project**: `debian` | **sim**: 0.9543 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:4919
+++ reveal:train:14963
@@ -4,7 +4,8 @@
  StringValue ( key ) ;
  GetCipher ( self , ctx ) ;
  key_len = EVP_CIPHER_CTX_key_length ( ctx ) ;
  if ( RSTRING_LEN ( key ) != key_len ) ossl_raise ( rb_eArgError , "key must be %d bytes" , key_len ) ;
  if ( EVP_CipherInit_ex ( ctx , NULL , NULL , ( unsigned char * ) RSTRING_PTR ( key ) , NULL , - 1 ) != 1 ) ossl_raise ( eCipherError , NULL ) ;
+ rb_ivar_set ( self , id_key_set , Qtrue ) ;
  return key ;
  }
```

## reveal_clean_4920_7845
- **IDs**: `reveal:train:4920` -> `reveal:train:7845` | **func**: `id_h` | **project**: `debian` | **sim**: 0.9404 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:4920
+++ reveal:train:7845
@@ -2,11 +2,11 @@
  char name [ MAX_STRING_SIZE ] ;
  if ( sscanf ( c -> buffer , "%*d " MAX_STRING " %d" , name , & c -> protocol_version ) != 2 ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s)" , "ID" , c -> name , c -> hostname ) ;
  return false ;
  }
- if ( ! check_id ( name ) ) {
+ if ( ! check_id ( name ) || ! strcmp ( name , myself -> name ) ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s): %s" , "ID" , c -> name , c -> hostname , "invalid name" ) ;
  return false ;
  }
  if ( c -> outgoing ) {
  if ( strcmp ( c -> name , name ) ) {
@@ -27,10 +27,13 @@
  if ( bypass_security ) {
  if ( ! c -> config_tree ) {
  init_configuration ( & c -> config_tree ) ;
  }
  c -> allow_request = ACK ;
+ if ( ! c -> outgoing ) {
+ send_id ( c ) ;
+ }
  return send_ack ( c ) ;
  }
  if ( ! c -> config_tree ) {
  init_configuration ( & c -> config_tree ) ;
  if ( ! read_connection_config ( c ) ) {
@@ -40,7 +43,10 @@
  }
  if ( ! read_rsa_public_key ( c ) ) {
  return false ;
  }
  c -> allow_request = METAKEY ;
+ if ( ! c -> outgoing ) {
+ send_id ( c ) ;
+ }
  return send_metakey ( c ) ;
  }
```

## reveal_clean_4934_15382
- **IDs**: `reveal:train:4934` -> `reveal:train:15382` | **func**: `vc1_decode_i_blocks` | **project**: `debian` | **sim**: 0.9968 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4934
+++ reveal:train:15382
@@ -41,14 +41,14 @@
  dst [ 3 ] = dst [ 2 ] + 8 ;
  dst [ 4 ] = s -> dest [ 1 ] ;
  dst [ 5 ] = s -> dest [ 2 ] ;
  s -> dsp . clear_blocks ( s -> block [ 0 ] ) ;
  mb_pos = s -> mb_x + s -> mb_y * s -> mb_width ;
- s -> current_picture . f . mb_type [ mb_pos ] = MB_TYPE_INTRA ;
- s -> current_picture . f . qscale_table [ mb_pos ] = v -> pq ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 0 ] = 0 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 1 ] = 0 ;
+ s -> current_picture . mb_type [ mb_pos ] = MB_TYPE_INTRA ;
+ s -> current_picture . qscale_table [ mb_pos ] = v -> pq ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 0 ] = 0 ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 1 ] = 0 ;
  cbp = get_vlc2 ( & v -> s . gb , ff_msmp4_mb_i_vlc . table , MB_INTRA_VLC_BITS , 2 ) ;
  v -> s . ac_pred = get_bits1 ( & v -> s . gb ) ;
  for ( k = 0 ;
  k < 6 ;
  k ++ ) {
```

## reveal_clean_4942_11717
- **IDs**: `reveal:train:4942` -> `reveal:train:11717` | **func**: `fill_vaapi_pic` | **project**: `debian` | **sim**: 0.9875 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:4942
+++ reveal:train:11717
@@ -1,13 +1,13 @@
 static void fill_vaapi_pic ( VAPictureH264 * va_pic , Picture * pic , int pic_structure ) {
- if ( pic_structure == 0 ) pic_structure = pic -> f . reference ;
+ if ( pic_structure == 0 ) pic_structure = pic -> reference ;
  pic_structure &= PICT_FRAME ;
  va_pic -> picture_id = ff_vaapi_get_surface_id ( pic ) ;
  va_pic -> frame_idx = pic -> long_ref ? pic -> pic_id : pic -> frame_num ;
  va_pic -> flags = 0 ;
  if ( pic_structure != PICT_FRAME ) va_pic -> flags |= ( pic_structure & PICT_TOP_FIELD ) ? VA_PICTURE_H264_TOP_FIELD : VA_PICTURE_H264_BOTTOM_FIELD ;
- if ( pic -> f . reference ) va_pic -> flags |= pic -> long_ref ? VA_PICTURE_H264_LONG_TERM_REFERENCE : VA_PICTURE_H264_SHORT_TERM_REFERENCE ;
+ if ( pic -> reference ) va_pic -> flags |= pic -> long_ref ? VA_PICTURE_H264_LONG_TERM_REFERENCE : VA_PICTURE_H264_SHORT_TERM_REFERENCE ;
  va_pic -> TopFieldOrderCnt = 0 ;
  if ( pic -> field_poc [ 0 ] != INT_MAX ) va_pic -> TopFieldOrderCnt = pic -> field_poc [ 0 ] ;
  va_pic -> BottomFieldOrderCnt = 0 ;
  if ( pic -> field_poc [ 1 ] != INT_MAX ) va_pic -> BottomFieldOrderCnt = pic -> field_poc [ 1 ] ;
  }
```

## reveal_clean_4948_14316
- **IDs**: `reveal:train:4948` -> `reveal:train:14316` | **func**: `BN_MASK` | **project**: `debian` | **sim**: 0.9886 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:4948
+++ reveal:train:14316
@@ -137,10 +137,11 @@
  int BN_asc2bn ( BIGNUM * * a , const char * str ) ;
  int BN_gcd ( BIGNUM * r , const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  int BN_kronecker ( const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_inverse ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_sqrt ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
+ void BN_consttime_swap ( BN_ULONG swap , BIGNUM * a , BIGNUM * b , int nwords ) ;
  # ifndef OPENSSL_NO_DEPRECATED BIGNUM * BN_generate_prime ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , void ( * callback ) ( int , int , void * ) , void * cb_arg ) ;
  int BN_is_prime ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg ) ;
  int BN_is_prime_fasttest ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg , int do_trial_division ) ;
  # endif int BN_generate_prime_ex ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , BN_GENCB * cb ) ;
  int BN_is_prime_ex ( const BIGNUM * p , int nchecks , BN_CTX * ctx , BN_GENCB * cb ) ;
@@ -227,11 +228,15 @@
  \ if ( _bnum2 != NULL ) {
  \ assert ( ( _bnum2 -> top == 0 ) || \ ( _bnum2 -> d [ _bnum2 -> top - 1 ] != 0 ) ) ;
  \ bn_pollute ( _bnum2 ) ;
  \ }
  \ }
- while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # endif # define bn_correct_top ( a ) \ {
+ while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # define bn_check_size ( bn , bits ) bn_wcheck_size ( bn , ( ( bits + BN_BITS2 - 1 ) ) / BN_BITS2 ) # define bn_wcheck_size ( bn , words ) \ do {
+ \ const BIGNUM * _bnum2 = ( bn ) ;
+ \ assert ( words <= ( _bnum2 ) -> dmax && words >= ( _bnum2 ) -> top ) ;
+ \ }
+ while ( 0 ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # define bn_check_size ( bn , bits ) # define bn_wcheck_size ( bn , words ) # endif # define bn_correct_top ( a ) \ {
  \ BN_ULONG * ftl ;
  \ int tmp_top = ( a ) -> top ;
  \ if ( tmp_top > 0 ) \ {
  \ for ( ftl = & ( ( a ) -> d [ tmp_top - 1 ] ) ;
  tmp_top > 0 ;
```
