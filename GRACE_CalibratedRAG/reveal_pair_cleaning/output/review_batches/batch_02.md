# ReVeal Stage 1 Candidates — Batch 02/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_751_17730
- **IDs**: `reveal:train:751` -> `reveal:train:17730` | **func**: `xsltEvalStaticAttrValueTemplate` | **project**: `chrome` | **sim**: 0.9737 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:751
+++ reveal:train:17730
@@ -1,9 +1,9 @@
 const xmlChar * xsltEvalStaticAttrValueTemplate ( xsltStylesheetPtr style , xmlNodePtr inst , const xmlChar * name , const xmlChar * ns , int * found ) {
  const xmlChar * ret ;
  xmlChar * expr ;
- if ( ( style == NULL ) || ( inst == NULL ) || ( name == NULL ) ) return ( NULL ) ;
+ if ( ( style == NULL ) || ( inst == NULL ) || ( name == NULL ) || ( inst -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  expr = xsltGetNsProp ( inst , name , ns ) ;
  if ( expr == NULL ) {
  * found = 0 ;
  return ( NULL ) ;
  }
```

## reveal_clean_768_12235
- **IDs**: `reveal:train:768` -> `reveal:train:12235` | **func**: `vp9_fht16x16_c` | **project**: `chrome` | **sim**: 0.9843 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_fht16x16_c ( const int16_t * input , int16_t * output , int stride , int tx_type )`
- **after_sig**: `void vp9_fht16x16_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type )`
```diff
--- reveal:train:768
+++ reveal:train:12235
@@ -1,14 +1,14 @@
-void vp9_fht16x16_c ( const int16_t * input , int16_t * output , int stride , int tx_type ) {
+void vp9_fht16x16_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type ) {
  if ( tx_type == DCT_DCT ) {
  vp9_fdct16x16_c ( input , output , stride ) ;
  }
  else {
- int16_t out [ 256 ] ;
- int16_t * outptr = & out [ 0 ] ;
+ tran_low_t out [ 256 ] ;
+ tran_low_t * outptr = & out [ 0 ] ;
  int i , j ;
- int16_t temp_in [ 16 ] , temp_out [ 16 ] ;
+ tran_low_t temp_in [ 16 ] , temp_out [ 16 ] ;
  const transform_2d ht = FHT_16 [ tx_type ] ;
  for ( i = 0 ;
  i < 16 ;
  ++ i ) {
  for ( j = 0 ;
```

## reveal_clean_778_165
- **IDs**: `reveal:train:778` -> `reveal:train:165` | **func**: `copy_partitioning` | **project**: `chrome` | **sim**: 0.9712 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void copy_partitioning ( VP9_COMMON * cm , MODE_INFO * * mi_8x8 , MODE_INFO * * prev_mi_8x8 )`
- **after_sig**: `static void copy_partitioning ( VP9_COMMON * cm , MODE_INFO * mi_8x8 , MODE_INFO * prev_mi_8x8 )`
```diff
--- reveal:train:778
+++ reveal:train:165
@@ -1,19 +1,19 @@
-static void copy_partitioning ( VP9_COMMON * cm , MODE_INFO * * mi_8x8 , MODE_INFO * * prev_mi_8x8 ) {
+static void copy_partitioning ( VP9_COMMON * cm , MODE_INFO * mi_8x8 , MODE_INFO * prev_mi_8x8 ) {
  const int mis = cm -> mi_stride ;
  int block_row , block_col ;
  for ( block_row = 0 ;
  block_row < 8 ;
  ++ block_row ) {
  for ( block_col = 0 ;
  block_col < 8 ;
  ++ block_col ) {
- MODE_INFO * const prev_mi = prev_mi_8x8 [ block_row * mis + block_col ] ;
+ MODE_INFO * const prev_mi = prev_mi_8x8 [ block_row * mis + block_col ] . src_mi ;
  const BLOCK_SIZE sb_type = prev_mi ? prev_mi -> mbmi . sb_type : 0 ;
  if ( prev_mi ) {
  const ptrdiff_t offset = prev_mi - cm -> prev_mi ;
- mi_8x8 [ block_row * mis + block_col ] = cm -> mi + offset ;
- mi_8x8 [ block_row * mis + block_col ] -> mbmi . sb_type = sb_type ;
+ mi_8x8 [ block_row * mis + block_col ] . src_mi = cm -> mi + offset ;
+ mi_8x8 [ block_row * mis + block_col ] . src_mi -> mbmi . sb_type = sb_type ;
  }
  }
  }
  }
```

## reveal_clean_825_478
- **IDs**: `reveal:train:825` -> `reveal:train:478` | **func**: `pdf_process_extgstate` | **project**: `debian` | **sim**: 0.9915 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:825
+++ reveal:train:478
@@ -57,11 +57,10 @@
  fz_colorspace * colorspace ;
  int colorspace_n = 1 ;
  int k , luminosity ;
  fz_var ( xobj ) ;
  group = pdf_dict_get ( ctx , obj , PDF_NAME_G ) ;
- if ( ! group ) fz_throw ( ctx , FZ_ERROR_SYNTAX , "cannot load softmask xobject (%d 0 R)" , pdf_to_num ( ctx , obj ) ) ;
  xobj = pdf_load_xobject ( ctx , csi -> doc , group ) ;
  fz_try ( ctx ) {
  colorspace = pdf_xobject_colorspace ( ctx , xobj ) ;
  if ( colorspace ) colorspace_n = fz_colorspace_n ( ctx , colorspace ) ;
  for ( k = 0 ;
```

## reveal_clean_842_1765
- **IDs**: `reveal:train:842` -> `reveal:train:1765` | **func**: `ff_MPV_common_frame_size_change` | **project**: `debian` | **sim**: 0.9836 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:842
+++ reveal:train:1765
@@ -11,13 +11,13 @@
  i ++ ) {
  av_freep ( & s -> thread_context [ i ] ) ;
  }
  }
  else free_duplicate_context ( s ) ;
- free_context_frame ( s ) ;
+ if ( ( err = free_context_frame ( s ) ) < 0 ) return err ;
  if ( s -> picture ) for ( i = 0 ;
- i < s -> picture_count ;
+ i < MAX_PICTURE_COUNT ;
  i ++ ) {
  s -> picture [ i ] . needs_realloc = 1 ;
  }
  s -> last_picture_ptr = s -> next_picture_ptr = s -> current_picture_ptr = NULL ;
  if ( s -> codec_id == AV_CODEC_ID_MPEG2VIDEO && ! s -> progressive_sequence ) s -> mb_height = ( s -> height + 31 ) / 32 * 2 ;
```

## reveal_clean_878_10350
- **IDs**: `reveal:train:878` -> `reveal:train:10350` | **func**: `UConverter_toUnicode_CompoundText_OFFSETS` | **project**: `chrome` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void UConverter_toUnicode_CompoundText_OFFSETS ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV UConverter_toUnicode_CompoundText_OFFSETS ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:878
+++ reveal:train:10350
@@ -1,6 +1,6 @@
-static void UConverter_toUnicode_CompoundText_OFFSETS ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV UConverter_toUnicode_CompoundText_OFFSETS ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  const char * mySource = ( char * ) args -> source ;
  UChar * myTarget = args -> target ;
  const char * mySourceLimit = args -> sourceLimit ;
  const char * tmpSourceLimit = mySourceLimit ;
  uint32_t mySourceChar = 0x0000 ;
```

## reveal_clean_1010_1397
- **IDs**: `reveal:train:1010` -> `reveal:train:1397` | **func**: `_UTF16BEToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9996 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF16BEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF16BEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:1010
+++ reveal:train:1397
@@ -1,6 +1,6 @@
-static void _UTF16BEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF16BEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const uint8_t * source ;
  UChar * target ;
  int32_t * offsets ;
  uint32_t targetCapacity , length , count , sourceIndex ;
```

## reveal_clean_1026_2990
- **IDs**: `reveal:train:1026` -> `reveal:train:2990` | **func**: `kadmin_getpol` | **project**: `debian` | **sim**: 0.9761 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:1026
+++ reveal:train:2990
@@ -15,16 +15,15 @@
  printf ( _ ( "Maximum password life: %ld\n" ) , policy . pw_max_life ) ;
  printf ( _ ( "Minimum password life: %ld\n" ) , policy . pw_min_life ) ;
  printf ( _ ( "Minimum password length: %ld\n" ) , policy . pw_min_length ) ;
  printf ( _ ( "Minimum number of password character classes: %ld\n" ) , policy . pw_min_classes ) ;
  printf ( _ ( "Number of old keys kept: %ld\n" ) , policy . pw_history_num ) ;
- printf ( _ ( "Reference count: %ld\n" ) , policy . policy_refcnt ) ;
  printf ( _ ( "Maximum password failures before lockout: %lu\n" ) , ( unsigned long ) policy . pw_max_fail ) ;
  printf ( _ ( "Password failure count reset interval: %s\n" ) , strdur ( policy . pw_failcnt_interval ) ) ;
  printf ( _ ( "Password lockout duration: %s\n" ) , strdur ( policy . pw_lockout_duration ) ) ;
  if ( policy . allowed_keysalts != NULL ) printf ( _ ( "Allowed key/salt types: %s\n" ) , policy . allowed_keysalts ) ;
  }
  else {
- printf ( "\"%s\"\t%ld\t%ld\t%ld\t%ld\t%ld\t%ld\t%lu\t%ld\t%ld\t%s\n" , policy . policy , policy . pw_max_life , policy . pw_min_life , policy . pw_min_length , policy . pw_min_classes , policy . pw_history_num , policy . policy_refcnt , ( unsigned long ) policy . pw_max_fail , ( long ) policy . pw_failcnt_interval , ( long ) policy . pw_lockout_duration , ( policy . allowed_keysalts == NULL ) ? "-" : policy . allowed_keysalts ) ;
+ printf ( "\"%s\"\t%ld\t%ld\t%ld\t%ld\t%ld\t%ld\t%lu\t%ld\t%ld\t%s\n" , policy . policy , policy . pw_max_life , policy . pw_min_life , policy . pw_min_length , policy . pw_min_classes , policy . pw_history_num , 0 , ( unsigned long ) policy . pw_max_fail , ( long ) policy . pw_failcnt_interval , ( long ) policy . pw_lockout_duration , ( policy . allowed_keysalts == NULL ) ? "-" : policy . allowed_keysalts ) ;
  }
  kadm5_free_policy_ent ( handle , & policy ) ;
  }
```

## reveal_clean_1043_6622
- **IDs**: `reveal:train:1043` -> `reveal:train:6622` | **func**: `xsltNewLocale` | **project**: `chrome` | **sim**: 0.9811 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:1043
+++ reveal:train:6622
@@ -9,29 +9,30 @@
  for ( i = 0 ;
  i < XSLTMAX_ISO639LANGLEN && ISALPHA ( * p ) ;
  ++ i ) * q ++ = TOLOWER ( * p ++ ) ;
  if ( i == 0 ) return ( NULL ) ;
  llen = i ;
- * q ++ = '_' ;
  if ( * p ) {
  if ( * p ++ != '-' ) return ( NULL ) ;
+ * q ++ = '_' ;
  for ( i = 0 ;
  i < XSLTMAX_ISO3166CNTRYLEN && ISALPHA ( * p ) ;
  ++ i ) * q ++ = TOUPPER ( * p ++ ) ;
  if ( i == 0 || * p ) return ( NULL ) ;
  memcpy ( q , ".utf8" , 6 ) ;
  locale = newlocale ( LC_COLLATE_MASK , localeName , NULL ) ;
  if ( locale != NULL ) return ( locale ) ;
- q = localeName + llen + 1 ;
+ q = localeName + llen ;
  }
  memcpy ( q , ".utf8" , 6 ) ;
  locale = newlocale ( LC_COLLATE_MASK , localeName , NULL ) ;
  if ( locale != NULL ) return ( locale ) ;
  if ( llen != 2 ) return ( NULL ) ;
  region = ( char * ) xsltDefaultRegion ( ( xmlChar * ) localeName ) ;
  if ( region == NULL ) return ( NULL ) ;
- q = localeName + llen + 1 ;
+ q = localeName + llen ;
+ * q ++ = '_' ;
  * q ++ = region [ 0 ] ;
  * q ++ = region [ 1 ] ;
  memcpy ( q , ".utf8" , 6 ) ;
  locale = newlocale ( LC_COLLATE_MASK , localeName , NULL ) ;
  return ( locale ) ;
```

## reveal_clean_1064_13858
- **IDs**: `reveal:train:1064` -> `reveal:train:13858` | **func**: `h261_decode_frame` | **project**: `debian` | **sim**: 0.9793 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:1064
+++ reveal:train:13858
@@ -46,10 +46,10 @@
  h261_decode_gob ( h ) ;
  }
  ff_MPV_frame_end ( s ) ;
  assert ( s -> current_picture . f . pict_type == s -> current_picture_ptr -> f . pict_type ) ;
  assert ( s -> current_picture . f . pict_type == s -> pict_type ) ;
- * pict = s -> current_picture_ptr -> f ;
- ff_print_debug_info ( s , pict ) ;
+ if ( ( ret = av_frame_ref ( pict , & s -> current_picture_ptr -> f ) ) < 0 ) return ret ;
+ ff_print_debug_info ( s , s -> current_picture_ptr ) ;
  * got_frame = 1 ;
  return get_consumed_bytes ( s , buf_size ) ;
  }
```

## reveal_clean_1067_1567
- **IDs**: `reveal:train:1067` -> `reveal:train:1567` | **func**: `rv34_decode_intra_macroblock` | **project**: `debian` | **sim**: 0.9861 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1067
+++ reveal:train:1567
@@ -3,20 +3,20 @@
  int cbp , dist ;
  int mb_pos = s -> mb_x + s -> mb_y * s -> mb_stride ;
  memset ( r -> avail_cache , 0 , sizeof ( r -> avail_cache ) ) ;
  fill_rectangle ( r -> avail_cache + 6 , 2 , 2 , 4 , 1 , 4 ) ;
  dist = ( s -> mb_x - s -> resync_mb_x ) + ( s -> mb_y - s -> resync_mb_y ) * s -> mb_width ;
- if ( s -> mb_x && dist ) r -> avail_cache [ 5 ] = r -> avail_cache [ 9 ] = s -> current_picture_ptr -> f . mb_type [ mb_pos - 1 ] ;
- if ( dist >= s -> mb_width ) r -> avail_cache [ 2 ] = r -> avail_cache [ 3 ] = s -> current_picture_ptr -> f . mb_type [ mb_pos - s -> mb_stride ] ;
- if ( ( ( s -> mb_x + 1 ) < s -> mb_width ) && dist >= s -> mb_width - 1 ) r -> avail_cache [ 4 ] = s -> current_picture_ptr -> f . mb_type [ mb_pos - s -> mb_stride + 1 ] ;
- if ( s -> mb_x && dist > s -> mb_width ) r -> avail_cache [ 1 ] = s -> current_picture_ptr -> f . mb_type [ mb_pos - s -> mb_stride - 1 ] ;
+ if ( s -> mb_x && dist ) r -> avail_cache [ 5 ] = r -> avail_cache [ 9 ] = s -> current_picture_ptr -> mb_type [ mb_pos - 1 ] ;
+ if ( dist >= s -> mb_width ) r -> avail_cache [ 2 ] = r -> avail_cache [ 3 ] = s -> current_picture_ptr -> mb_type [ mb_pos - s -> mb_stride ] ;
+ if ( ( ( s -> mb_x + 1 ) < s -> mb_width ) && dist >= s -> mb_width - 1 ) r -> avail_cache [ 4 ] = s -> current_picture_ptr -> mb_type [ mb_pos - s -> mb_stride + 1 ] ;
+ if ( s -> mb_x && dist > s -> mb_width ) r -> avail_cache [ 1 ] = s -> current_picture_ptr -> mb_type [ mb_pos - s -> mb_stride - 1 ] ;
  s -> qscale = r -> si . quant ;
  cbp = rv34_decode_intra_mb_header ( r , intra_types ) ;
  r -> cbp_luma [ mb_pos ] = cbp ;
  r -> cbp_chroma [ mb_pos ] = cbp >> 16 ;
  r -> deblock_coefs [ mb_pos ] = 0xFFFF ;
- s -> current_picture_ptr -> f . qscale_table [ mb_pos ] = s -> qscale ;
+ s -> current_picture_ptr -> qscale_table [ mb_pos ] = s -> qscale ;
  if ( cbp == - 1 ) return - 1 ;
  if ( r -> is16 ) {
  rv34_output_i16x16 ( r , intra_types , cbp ) ;
  return 0 ;
  }
```

## reveal_clean_1081_1022
- **IDs**: `reveal:train:1081` -> `reveal:train:1022` | **func**: `get_aq_c_strength` | **project**: `chrome` | **sim**: 0.9189 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int get_aq_c_strength ( int q_index )`
- **after_sig**: `static int get_aq_c_strength ( int q_index , vpx_bit_depth_t bit_depth )`
```diff
--- reveal:train:1081
+++ reveal:train:1022
@@ -1,4 +1,4 @@
-static int get_aq_c_strength ( int q_index ) {
- int base_quant = vp9_ac_quant ( q_index , 0 ) / 4 ;
+static int get_aq_c_strength ( int q_index , vpx_bit_depth_t bit_depth ) {
+ const int base_quant = vp9_ac_quant ( q_index , 0 , bit_depth ) / 4 ;
  return ( base_quant > 20 ) + ( base_quant > 45 ) ;
  }
```

## reveal_clean_1104_13592
- **IDs**: `reveal:train:1104` -> `reveal:train:13592` | **func**: `iax2_add_ts_fields` | **project**: `debian` | **sim**: 0.9184 | **n_edits**: 6 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , iax_packet_data * iax_packet , guint16 shortts )`
- **after_sig**: `static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , tvbuff_t * tvb , iax_packet_data * iax_packet , guint16 shortts )`
```diff
--- reveal:train:1104
+++ reveal:train:13592
@@ -1,31 +1,36 @@
-static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , iax_packet_data * iax_packet , guint16 shortts ) {
- guint32 longts = shortts ;
+static void iax2_add_ts_fields ( packet_info * pinfo , proto_tree * iax2_tree , tvbuff_t * tvb , iax_packet_data * iax_packet , guint16 shortts ) {
+ guint longts = shortts ;
  nstime_t ts ;
  proto_item * item ;
  if ( iax_packet -> call_data == NULL ) {
  return ;
  }
  if ( iax_packet -> abstime . secs == - 1 ) {
  time_t start_secs = iax_packet -> call_data -> start_time . secs ;
  time_t abs_secs = start_secs + longts / 1000 ;
+ if ( pinfo -> abs_ts . secs - abs_secs > MAX_SECS_DIFF ) {
+ proto_tree_add_expert ( iax2_tree , pinfo , & ei_iax_invalid_ts , tvb , 0 , 0 ) ;
+ }
+ else {
  while ( abs_secs < pinfo -> fd -> abs_ts . secs - 16 ) {
  longts += 32768 ;
  abs_secs = start_secs + longts / 1000 ;
+ }
  }
  iax_packet -> abstime . secs = abs_secs ;
  iax_packet -> abstime . nsecs = iax_packet -> call_data -> start_time . nsecs + ( longts % 1000 ) * 1000000 ;
  if ( iax_packet -> abstime . nsecs >= 1000000000 ) {
  iax_packet -> abstime . nsecs -= 1000000000 ;
  iax_packet -> abstime . secs ++ ;
  }
  }
  iax2_info -> timestamp = longts ;
  if ( iax2_tree ) {
- item = proto_tree_add_time ( iax2_tree , hf_iax2_absts , NULL , 0 , 0 , & iax_packet -> abstime ) ;
+ item = proto_tree_add_time ( iax2_tree , hf_iax2_absts , tvb , 0 , 0 , & iax_packet -> abstime ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  ts = pinfo -> fd -> abs_ts ;
  nstime_delta ( & ts , & ts , & iax_packet -> abstime ) ;
- item = proto_tree_add_time ( iax2_tree , hf_iax2_lateness , NULL , 0 , 0 , & ts ) ;
+ item = proto_tree_add_time ( iax2_tree , hf_iax2_lateness , tvb , 0 , 0 , & ts ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  }
  }
```

## reveal_clean_1117_2441
- **IDs**: `reveal:train:1117` -> `reveal:train:2441` | **func**: `parse_CCategorizationSpec` | **project**: `debian` | **sim**: 0.9796 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `int parse_CCategorizationSpec ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
- **after_sig**: `int parse_CCategorizationSpec ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
```diff
--- reveal:train:1117
+++ reveal:train:2441
@@ -1,19 +1,19 @@
-int parse_CCategorizationSpec ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
+int parse_CCategorizationSpec ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
  proto_item * item ;
  proto_tree * tree ;
  const char * txt ;
  va_list ap ;
  va_start ( ap , fmt ) ;
  txt = wmem_strdup_vprintf ( wmem_packet_scope ( ) , fmt , ap ) ;
  va_end ( ap ) ;
  tree = proto_tree_add_subtree ( parent_tree , tvb , offset , 0 , ett_CCategorizationSpec , & item , txt ) ;
  offset = parse_CColumnSet ( tvb , offset , tree , "csColumns" ) ;
- offset = parse_CCategSpec ( tvb , offset , tree , pad_tree , "Spec" ) ;
+ offset = parse_CCategSpec ( tvb , pinfo , offset , tree , pad_tree , "Spec" ) ;
  offset = parse_CAggregSet ( tvb , offset , tree , pad_tree , "AggregSet" ) ;
  offset = parse_CSortAggregSet ( tvb , offset , tree , pad_tree , "SortAggregSet" ) ;
- offset = parse_CInGroupSortAggregSets ( tvb , offset , tree , pad_tree , "InGroupSortAggregSets" ) ;
+ offset = parse_CInGroupSortAggregSets ( tvb , pinfo , offset , tree , pad_tree , "InGroupSortAggregSets" ) ;
  proto_tree_add_item ( tree , hf_mswsp_categorizationspec_cmaxres , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  offset += 4 ;
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_1163_9062
- **IDs**: `reveal:train:1163` -> `reveal:train:9062` | **func**: `check_best_zero_mv` | **project**: `chrome` | **sim**: 0.9805 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: True (condition_strengthened)
- **before_sig**: `static int check_best_zero_mv ( const VP9_COMP * cpi , const uint8_t mode_context [ MAX_REF_FRAMES ] , int_mv frame_mv [ MB_MODE_COUNT ] [ MAX_REF_FRAMES ] , int inter_mode_mask , `
- **after_sig**: `static int check_best_zero_mv ( const VP9_COMP * cpi , const uint8_t mode_context [ MAX_REF_FRAMES ] , int_mv frame_mv [ MB_MODE_COUNT ] [ MAX_REF_FRAMES ] , int this_mode , const `
```diff
--- reveal:train:1163
+++ reveal:train:9062
@@ -1,7 +1,7 @@
-static int check_best_zero_mv ( const VP9_COMP * cpi , const uint8_t mode_context [ MAX_REF_FRAMES ] , int_mv frame_mv [ MB_MODE_COUNT ] [ MAX_REF_FRAMES ] , int inter_mode_mask , int this_mode , const MV_REFERENCE_FRAME ref_frames [ 2 ] ) {
- if ( ( inter_mode_mask & ( 1 << ZEROMV ) ) && ( this_mode == NEARMV || this_mode == NEARESTMV || this_mode == ZEROMV ) && frame_mv [ this_mode ] [ ref_frames [ 0 ] ] . as_int == 0 && ( ref_frames [ 1 ] == NONE || frame_mv [ this_mode ] [ ref_frames [ 1 ] ] . as_int == 0 ) ) {
+static int check_best_zero_mv ( const VP9_COMP * cpi , const uint8_t mode_context [ MAX_REF_FRAMES ] , int_mv frame_mv [ MB_MODE_COUNT ] [ MAX_REF_FRAMES ] , int this_mode , const MV_REFERENCE_FRAME ref_frames [ 2 ] ) {
+ if ( ( this_mode == NEARMV || this_mode == NEARESTMV || this_mode == ZEROMV ) && frame_mv [ this_mode ] [ ref_frames [ 0 ] ] . as_int == 0 && ( ref_frames [ 1 ] == NONE || frame_mv [ this_mode ] [ ref_frames [ 1 ] ] . as_int == 0 ) ) {
  int rfc = mode_context [ ref_frames [ 0 ] ] ;
  int c1 = cost_mv_ref ( cpi , NEARMV , rfc ) ;
  int c2 = cost_mv_ref ( cpi , NEARESTMV , rfc ) ;
  int c3 = cost_mv_ref ( cpi , ZEROMV , rfc ) ;
  if ( this_mode == NEARMV ) {
```

## reveal_clean_1182_11434
- **IDs**: `reveal:train:1182` -> `reveal:train:11434` | **func**: `truemotion1_decode_header` | **project**: `debian` | **sim**: 0.99 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:1182
+++ reveal:train:11434
@@ -70,11 +70,11 @@
  }
  else new_pix_fmt = AV_PIX_FMT_RGB555 ;
  s -> w >>= width_shift ;
  if ( ( ret = av_image_check_size ( s -> w , s -> h , 0 , s -> avctx ) ) < 0 ) return ret ;
  if ( s -> w != s -> avctx -> width || s -> h != s -> avctx -> height || new_pix_fmt != s -> avctx -> pix_fmt ) {
- if ( s -> frame . data [ 0 ] ) s -> avctx -> release_buffer ( s -> avctx , & s -> frame ) ;
+ av_frame_unref ( & s -> frame ) ;
  s -> avctx -> sample_aspect_ratio = ( AVRational ) {
  1 << width_shift , 1 }
  ;
  s -> avctx -> pix_fmt = new_pix_fmt ;
  avcodec_set_dimensions ( s -> avctx , s -> w , s -> h ) ;
```

## reveal_clean_1192_12462
- **IDs**: `reveal:train:1192` -> `reveal:train:12462` | **func**: `hb_shape_plan_create_cached` | **project**: `chrome` | **sim**: 0.9822 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:1192
+++ reveal:train:12462
@@ -19,10 +19,11 @@
  node = node -> next ) if ( hb_shape_plan_matches ( node -> shape_plan , & proposal ) ) {
  DEBUG_MSG_FUNC ( SHAPE_PLAN , node -> shape_plan , "fulfilled from cache" ) ;
  return hb_shape_plan_reference ( node -> shape_plan ) ;
  }
  hb_shape_plan_t * shape_plan = hb_shape_plan_create ( face , props , user_features , num_user_features , shaper_list ) ;
+ if ( unlikely ( hb_object_is_inert ( face ) ) ) return shape_plan ;
  if ( hb_non_global_user_features_present ( user_features , num_user_features ) ) return shape_plan ;
  hb_face_t : : plan_node_t * node = ( hb_face_t : : plan_node_t * ) calloc ( 1 , sizeof ( hb_face_t : : plan_node_t ) ) ;
  if ( unlikely ( ! node ) ) return shape_plan ;
  node -> shape_plan = shape_plan ;
  node -> next = cached_plan_nodes ;
```

## reveal_clean_1195_6820
- **IDs**: `reveal:train:1195` -> `reveal:train:6820` | **func**: `TestHeapFunctions` | **project**: `chrome` | **sim**: 0.94 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:1195
+++ reveal:train:6820
@@ -5,12 +5,10 @@
  UVersionInfo unicodeVersion = {
  0 , 0 , 0 , 0 }
  ;
  icuDataDir = safeGetICUDataDirectory ( ) ;
  ctest_resetICU ( ) ;
- u_setMemoryFunctions ( & gContext , myMemAlloc , myMemRealloc , myMemFree , & status ) ;
- TEST_STATUS ( status , U_INVALID_STATE_ERROR ) ;
  u_cleanup ( ) ;
  status = U_ZERO_ERROR ;
  u_setMemoryFunctions ( & gContext , NULL , myMemRealloc , myMemFree , & status ) ;
  TEST_STATUS ( status , U_ILLEGAL_ARGUMENT_ERROR ) ;
  status = U_ZERO_ERROR ;
@@ -26,12 +24,10 @@
  TEST_STATUS ( status , U_ZERO_ERROR ) ;
  status = U_ZERO_ERROR ;
  u_setDataDirectory ( icuDataDir ) ;
  u_init ( & status ) ;
  TEST_STATUS ( status , U_ZERO_ERROR ) ;
- u_setMemoryFunctions ( NULL , myMemAlloc , myMemRealloc , myMemFree , & status ) ;
- TEST_STATUS ( status , U_INVALID_STATE_ERROR ) ;
  gBlockCount = 0 ;
  status = U_ZERO_ERROR ;
  rb = ures_open ( NULL , "es" , & status ) ;
  TEST_STATUS ( status , U_ZERO_ERROR ) ;
  if ( gBlockCount == 0 ) {
```

## reveal_clean_1222_13261
- **IDs**: `reveal:train:1222` -> `reveal:train:13261` | **func**: `initial_reordering_consonant_syllable` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:1222
+++ reveal:train:13261
@@ -107,11 +107,11 @@
  {
  indic_position_t last_pos = POS_START ;
  for ( unsigned int i = start ;
  i < end ;
  i ++ ) {
- if ( ( FLAG ( info [ i ] . indic_category ( ) ) & ( JOINER_FLAGS | FLAG ( OT_N ) | FLAG ( OT_RS ) | MEDIAL_FLAGS | HALANT_OR_COENG_FLAGS ) ) ) {
+ if ( ( FLAG_SAFE ( info [ i ] . indic_category ( ) ) & ( JOINER_FLAGS | FLAG ( OT_N ) | FLAG ( OT_RS ) | MEDIAL_FLAGS | HALANT_OR_COENG_FLAGS ) ) ) {
  info [ i ] . indic_position ( ) = last_pos ;
  if ( unlikely ( info [ i ] . indic_category ( ) == OT_H && info [ i ] . indic_position ( ) == POS_PRE_M ) ) {
  for ( unsigned int j = i ;
  j > start ;
  j -- ) if ( info [ j - 1 ] . indic_position ( ) != POS_PRE_M ) {
```

## reveal_clean_1246_15095
- **IDs**: `reveal:train:1246` -> `reveal:train:15095` | **func**: `srtp_add_address` | **project**: `debian` | **sim**: 0.9621 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (call_added)
- **before_sig**: `void srtp_add_address ( packet_info * pinfo , address * addr , int port , int other_port , const gchar * setup_method , guint32 setup_frame_number , gboolean is_video _U_ , GHashTa`
- **after_sig**: `void srtp_add_address ( packet_info * pinfo , address * addr , int port , int other_port , const gchar * setup_method , guint32 setup_frame_number , gboolean is_video _U_ , rtp_dyn`
```diff
--- reveal:train:1246
+++ reveal:train:15095
@@ -1,6 +1,6 @@
-void srtp_add_address ( packet_info * pinfo , address * addr , int port , int other_port , const gchar * setup_method , guint32 setup_frame_number , gboolean is_video _U_ , GHashTable * rtp_dyn_payload , struct srtp_info * srtp_info ) {
+void srtp_add_address ( packet_info * pinfo , address * addr , int port , int other_port , const gchar * setup_method , guint32 setup_frame_number , gboolean is_video _U_ , rtp_dyn_payload_t * rtp_dyn_payload , struct srtp_info * srtp_info ) {
  address null_addr ;
  conversation_t * p_conv ;
  struct _rtp_conversation_info * p_conv_data = NULL ;
  if ( ( pinfo -> fd -> flags . visited ) || ( rtp_handle == NULL ) ) {
  return ;
@@ -28,14 +28,19 @@
  DENDENT ( ) ;
  }
  # ifdef DEBUG_CONVERSATION else {
  DPRINT ( ( "conversation already exists" ) ) ;
  }
- # endif if ( p_conv_data -> rtp_dyn_payload != rtp_dyn_payload ) rtp_free_hash_dyn_payload ( p_conv_data -> rtp_dyn_payload ) ;
+ # endif if ( p_conv_data -> rtp_dyn_payload != rtp_dyn_payload ) {
+ rtp_dyn_payload_free ( p_conv_data -> rtp_dyn_payload ) ;
+ p_conv_data -> rtp_dyn_payload = rtp_dyn_payload_ref ( rtp_dyn_payload ) ;
+ }
+ else {
+ DPRINT ( ( "passed-in rtp_dyn_payload is the same as in the conversation" ) ) ;
+ }
  g_strlcpy ( p_conv_data -> method , setup_method , MAX_RTP_SETUP_METHOD_SIZE + 1 ) ;
  p_conv_data -> frame_number = setup_frame_number ;
  p_conv_data -> is_video = is_video ;
- p_conv_data -> rtp_dyn_payload = rtp_dyn_payload ;
  p_conv_data -> srtp_info = srtp_info ;
  p_conv_data -> bta2dp_info = NULL ;
  p_conv_data -> btvdp_info = NULL ;
  }
```

## reveal_clean_1304_8955
- **IDs**: `reveal:train:1304` -> `reveal:train:8955` | **func**: `xsltAttrListTemplateProcess` | **project**: `chrome` | **sim**: 0.9957 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:1304
+++ reveal:train:8955
@@ -2,11 +2,11 @@
  xmlAttrPtr attr , copy , last ;
  xmlNodePtr oldInsert , text ;
  xmlNsPtr origNs = NULL , copyNs = NULL ;
  const xmlChar * value ;
  xmlChar * valueAVT ;
- if ( ( ctxt == NULL ) || ( target == NULL ) || ( attrs == NULL ) ) return ( NULL ) ;
+ if ( ( ctxt == NULL ) || ( target == NULL ) || ( attrs == NULL ) || ( target -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  oldInsert = ctxt -> insert ;
  ctxt -> insert = target ;
  if ( target -> properties ) {
  last = target -> properties ;
  while ( last -> next != NULL ) last = last -> next ;
```

## reveal_clean_1354_10868
- **IDs**: `reveal:train:1354` -> `reveal:train:10868` | **func**: `rd_pick_intra_sby_mode` | **project**: `chrome` | **sim**: 0.9932 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1354
+++ reveal:train:10868
@@ -1,10 +1,10 @@
 static int64_t rd_pick_intra_sby_mode ( VP9_COMP * cpi , MACROBLOCK * x , int * rate , int * rate_tokenonly , int64_t * distortion , int * skippable , BLOCK_SIZE bsize , int64_t tx_cache [ TX_MODES ] , int64_t best_rd ) {
  PREDICTION_MODE mode ;
  PREDICTION_MODE mode_selected = DC_PRED ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MODE_INFO * const mic = xd -> mi [ 0 ] ;
+ MODE_INFO * const mic = xd -> mi [ 0 ] . src_mi ;
  int this_rate , this_rate_tokenonly , s ;
  int64_t this_distortion , this_rd ;
  TX_SIZE best_tx = TX_4X4 ;
  int i ;
  int * bmode_costs = cpi -> mbmode_cost ;
@@ -13,12 +13,12 @@
  i ++ ) tx_cache [ i ] = INT64_MAX ;
  for ( mode = DC_PRED ;
  mode <= TM_PRED ;
  mode ++ ) {
  int64_t local_tx_cache [ TX_MODES ] ;
- MODE_INFO * above_mi = xd -> mi [ - xd -> mi_stride ] ;
- MODE_INFO * left_mi = xd -> left_available ? xd -> mi [ - 1 ] : NULL ;
+ MODE_INFO * above_mi = xd -> mi [ - xd -> mi_stride ] . src_mi ;
+ MODE_INFO * left_mi = xd -> left_available ? xd -> mi [ - 1 ] . src_mi : NULL ;
  if ( cpi -> common . frame_type == KEY_FRAME ) {
  const PREDICTION_MODE A = vp9_above_block_mode ( mic , above_mi , 0 ) ;
  const PREDICTION_MODE L = vp9_left_block_mode ( mic , left_mi , 0 ) ;
  bmode_costs = cpi -> y_mode_costs [ A ] [ L ] ;
  }
```

## reveal_clean_1356_9543
- **IDs**: `reveal:train:1356` -> `reveal:train:9543` | **func**: `bn_sqr_comba4` | **project**: `debian` | **sim**: 0.9903 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:1356
+++ reveal:train:9543
@@ -1,7 +1,6 @@
 void bn_sqr_comba4 ( BN_ULONG * r , const BN_ULONG * a ) {
- BN_ULONG t1 , t2 ;
  BN_ULONG c1 , c2 , c3 ;
  c1 = 0 ;
  c2 = 0 ;
  c3 = 0 ;
  sqr_add_c ( a , 0 , c1 , c2 , c3 ) ;
```

## reveal_clean_1359_12925
- **IDs**: `reveal:train:1359` -> `reveal:train:12925` | **func**: `execstack2_continue` | **project**: `debian` | **sim**: 0.9688 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:1359
+++ reveal:train:12925
@@ -1,4 +1,4 @@
 static int execstack2_continue ( i_ctx_t * i_ctx_p ) {
  os_ptr op = osp ;
- return do_execstack ( i_ctx_p , op -> value . boolval , op - 1 ) ;
+ return do_execstack ( i_ctx_p , op -> value . boolval , true , op - 1 ) ;
  }
```

## reveal_clean_1430_15757
- **IDs**: `reveal:train:1430` -> `reveal:train:15757` | **func**: `vp9_create_compressor` | **project**: `chrome` | **sim**: 0.9961 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:1430
+++ reveal:train:15757
@@ -161,11 +161,14 @@
  for ( i = 0 ;
  i < BLOCK_SIZES ;
  ++ i ) {
  for ( j = 0 ;
  j < MAX_MODES ;
- ++ j ) cpi -> rd . thresh_freq_fact [ i ] [ j ] = 32 ;
+ ++ j ) {
+ cpi -> rd . thresh_freq_fact [ i ] [ j ] = 32 ;
+ cpi -> rd . mode_map [ i ] [ j ] = j ;
+ }
  }
  # define BFP ( BT , SDF , SDAF , VF , SVF , SVAF , SDX3F , SDX8F , SDX4DF ) cpi -> fn_ptr [ BT ] . sdf = SDF ;
  cpi -> fn_ptr [ BT ] . sdaf = SDAF ;
  cpi -> fn_ptr [ BT ] . vf = VF ;
  cpi -> fn_ptr [ BT ] . svf = SVF ;
```

## reveal_clean_1489_5324
- **IDs**: `reveal:train:1489` -> `reveal:train:5324` | **func**: `mi_repair_parallel` | **project**: `debian` | **sim**: 0.9913 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `int mi_repair_parallel ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick )`
- **after_sig**: `int mi_repair_parallel ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick , my_bool no_copy_stat )`
```diff
--- reveal:train:1489
+++ reveal:train:5324
@@ -1,6 +1,6 @@
-int mi_repair_parallel ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick ) {
+int mi_repair_parallel ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick , my_bool no_copy_stat ) {
  int got_error ;
  uint i , key , total_key_length , istep ;
  ulong rec_length ;
  ha_rows start_records ;
  my_off_t new_header_length , del ;
@@ -206,13 +206,16 @@
  err : got_error |= flush_blocks ( param , share -> key_cache , share -> kfile ) ;
  ( void ) end_io_cache ( & info -> rec_cache ) ;
  if ( ! rep_quick ) ( void ) end_io_cache ( & new_data_cache ) ;
  if ( ! got_error ) {
  if ( new_file >= 0 ) {
+ myf flags = 0 ;
+ if ( param -> testflag & T_BACKUP_DATA ) flags |= MY_REDEL_MAKE_BACKUP ;
+ if ( no_copy_stat ) flags |= MY_REDEL_NO_COPY_STAT ;
  mysql_file_close ( new_file , MYF ( 0 ) ) ;
  info -> dfile = new_file = - 1 ;
- if ( change_to_newfile ( share -> data_file_name , MI_NAME_DEXT , DATA_TMP_EXT , ( param -> testflag & T_BACKUP_DATA ? MYF ( MY_REDEL_MAKE_BACKUP ) : MYF ( 0 ) ) ) || mi_open_datafile ( info , share , name , - 1 ) ) got_error = 1 ;
+ if ( change_to_newfile ( share -> data_file_name , MI_NAME_DEXT , DATA_TMP_EXT , flags ) || mi_open_datafile ( info , share , name , - 1 ) ) got_error = 1 ;
  }
  }
  if ( got_error ) {
  if ( ! param -> error_printed ) mi_check_print_error ( param , "%d when fixing table" , my_errno ) ;
  if ( new_file >= 0 ) {
```

## reveal_clean_1506_9564
- **IDs**: `reveal:train:1506` -> `reveal:train:9564` | **func**: `dissect_pbb_tlvblock` | **project**: `debian` | **sim**: 0.9955 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:1506
+++ reveal:train:9564
@@ -125,20 +125,22 @@
  if ( ( tlvFlags & TLV_HAS_MULTIVALUE ) == 0 ) {
  offset += length ;
  }
  else {
  int i ;
- guint8 c = indexEnd - indexStart + 1 ;
+ guint c = indexEnd - indexStart + 1 ;
+ if ( c > 0 ) {
  tlvValue_tree = proto_item_add_subtree ( tlvValue_item , ett_packetbb_tlv_value ) ;
  for ( i = indexStart ;
  i <= indexEnd ;
  i ++ ) {
  proto_tree_add_item ( tlvValue_tree , hf_packetbb_tlv_multivalue , tvb , offset , length / c , ENC_NA ) ;
  offset += ( length / c ) ;
  }
  }
  }
+ }
  tlvCount ++ ;
  }
  proto_item_append_text ( tlvBlock_item , " (%d TLVs)" , tlvCount ) ;
  return offset ;
  }
```

## reveal_clean_1508_3312
- **IDs**: `reveal:train:1508` -> `reveal:train:3312` | **func**: `_CompoundTextOpen` | **project**: `chrome` | **sim**: 0.9888 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _CompoundTextOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode )`
- **after_sig**: `static void U_CALLCONV _CompoundTextOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode )`
```diff
--- reveal:train:1508
+++ reveal:train:3312
@@ -1,13 +1,11 @@
-static void _CompoundTextOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode ) {
+static void U_CALLCONV _CompoundTextOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * errorCode ) {
  cnv -> extraInfo = uprv_malloc ( sizeof ( UConverterDataCompoundText ) ) ;
  if ( cnv -> extraInfo != NULL ) {
  UConverterDataCompoundText * myConverterData = ( UConverterDataCompoundText * ) cnv -> extraInfo ;
  UConverterNamePieces stackPieces ;
- UConverterLoadArgs stackArgs = {
- ( int32_t ) sizeof ( UConverterLoadArgs ) }
- ;
+ UConverterLoadArgs stackArgs = UCNV_LOAD_ARGS_INITIALIZER ;
  myConverterData -> myConverterArray [ COMPOUND_TEXT_SINGLE_0 ] = NULL ;
  myConverterData -> myConverterArray [ COMPOUND_TEXT_SINGLE_1 ] = ucnv_loadSharedData ( "icu-internal-compound-s1" , & stackPieces , & stackArgs , errorCode ) ;
  myConverterData -> myConverterArray [ COMPOUND_TEXT_SINGLE_2 ] = ucnv_loadSharedData ( "icu-internal-compound-s2" , & stackPieces , & stackArgs , errorCode ) ;
  myConverterData -> myConverterArray [ COMPOUND_TEXT_SINGLE_3 ] = ucnv_loadSharedData ( "icu-internal-compound-s3" , & stackPieces , & stackArgs , errorCode ) ;
  myConverterData -> myConverterArray [ COMPOUND_TEXT_DOUBLE_1 ] = ucnv_loadSharedData ( "icu-internal-compound-d1" , & stackPieces , & stackArgs , errorCode ) ;
```

## reveal_clean_1532_4709
- **IDs**: `reveal:train:1532` -> `reveal:train:4709` | **func**: `ImportCbYCrYQuantum` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:1532
+++ reveal:train:4709
@@ -14,11 +14,11 @@
  ssize_t n ;
  n = 0 ;
  quantum = 0 ;
  for ( x = 0 ;
  x < ( ssize_t ) number_pixels ;
- x += 2 ) {
+ x += 4 ) {
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  switch ( n % 3 ) {
  case 0 : {
```

## reveal_clean_1626_6217
- **IDs**: `reveal:train:1626` -> `reveal:train:6217` | **func**: `merge_directory_configs` | **project**: `debian` | **sim**: 0.9954 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:1626
+++ reveal:train:6217
@@ -158,7 +158,8 @@
  merged -> crypto_hash_href_pm = ( child -> crypto_hash_href_pm == NOT_SET ? parent -> crypto_hash_href_pm : child -> crypto_hash_href_pm ) ;
  merged -> crypto_hash_faction_pm = ( child -> crypto_hash_faction_pm == NOT_SET ? parent -> crypto_hash_faction_pm : child -> crypto_hash_faction_pm ) ;
  merged -> crypto_hash_location_pm = ( child -> crypto_hash_location_pm == NOT_SET ? parent -> crypto_hash_location_pm : child -> crypto_hash_location_pm ) ;
  merged -> crypto_hash_iframesrc_pm = ( child -> crypto_hash_iframesrc_pm == NOT_SET ? parent -> crypto_hash_iframesrc_pm : child -> crypto_hash_iframesrc_pm ) ;
  merged -> crypto_hash_framesrc_pm = ( child -> crypto_hash_framesrc_pm == NOT_SET ? parent -> crypto_hash_framesrc_pm : child -> crypto_hash_framesrc_pm ) ;
+ merged -> xml_external_entity = ( child -> xml_external_entity == NOT_SET ? parent -> xml_external_entity : child -> xml_external_entity ) ;
  return merged ;
  }
```

## reveal_clean_1682_6162
- **IDs**: `reveal:train:1682` -> `reveal:train:6162` | **func**: `fdct8` | **project**: `chrome` | **sim**: 0.9872 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `static void fdct8 ( const int16_t * input , int16_t * output )`
- **after_sig**: `static void fdct8 ( const tran_low_t * input , tran_low_t * output )`
```diff
--- reveal:train:1682
+++ reveal:train:6162
@@ -1,9 +1,9 @@
-static void fdct8 ( const int16_t * input , int16_t * output ) {
- int s0 , s1 , s2 , s3 , s4 , s5 , s6 , s7 ;
- int t0 , t1 , t2 , t3 ;
- int x0 , x1 , x2 , x3 ;
+static void fdct8 ( const tran_low_t * input , tran_low_t * output ) {
+ tran_high_t s0 , s1 , s2 , s3 , s4 , s5 , s6 , s7 ;
+ tran_high_t t0 , t1 , t2 , t3 ;
+ tran_high_t x0 , x1 , x2 , x3 ;
  s0 = input [ 0 ] + input [ 7 ] ;
  s1 = input [ 1 ] + input [ 6 ] ;
  s2 = input [ 2 ] + input [ 5 ] ;
  s3 = input [ 3 ] + input [ 4 ] ;
  s4 = input [ 3 ] - input [ 4 ] ;
```

## reveal_clean_1704_9982
- **IDs**: `reveal:train:1704` -> `reveal:train:9982` | **func**: `mszipd_init` | **project**: `debian` | **sim**: 0.9932 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1704
+++ reveal:train:9982
@@ -1,10 +1,10 @@
 struct mszipd_stream * mszipd_init ( struct mspack_system * system , struct mspack_file * input , struct mspack_file * output , int input_buffer_size , int repair_mode ) {
  struct mszipd_stream * zip ;
  if ( ! system ) return NULL ;
  input_buffer_size = ( input_buffer_size + 1 ) & - 2 ;
- if ( ! input_buffer_size ) return NULL ;
+ if ( input_buffer_size < 2 ) return NULL ;
  if ( ! ( zip = ( struct mszipd_stream * ) system -> alloc ( system , sizeof ( struct mszipd_stream ) ) ) ) {
  return NULL ;
  }
  zip -> inbuf = ( unsigned char * ) system -> alloc ( system , ( size_t ) input_buffer_size ) ;
  if ( ! zip -> inbuf ) {
```

## reveal_clean_1724_8820
- **IDs**: `reveal:train:1724` -> `reveal:train:8820` | **func**: `dissect_h225_Connect_UUIE` | **project**: `debian` | **sim**: 0.918 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:1724
+++ reveal:train:8820
@@ -2,10 +2,14 @@
   h225_packet_info * h225_pi ;
  offset = dissect_per_sequence ( tvb , offset , actx , tree , hf_index , ett_h225_Connect_UUIE , Connect_UUIE_sequence ) ;
   h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
  h225_pi -> cs_type = H225_CONNECT ;
- if ( contains_faststart == TRUE ) g_snprintf ( h225_pi -> frame_label , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ if ( contains_faststart ) {
+ char temp [ 50 ] ;
+ g_snprintf ( temp , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ g_strlcpy ( h225_pi -> frame_label , temp , 50 ) ;
+ }
  else g_snprintf ( h225_pi -> frame_label , 50 , "%s" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) ) ;
  }
  return offset ;
  }
```

## reveal_clean_1747_3481
- **IDs**: `reveal:train:1747` -> `reveal:train:3481` | **func**: `parse_CDbPropSet` | **project**: `debian` | **sim**: 0.9899 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CDbPropSet ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
- **after_sig**: `static int parse_CDbPropSet ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
```diff
--- reveal:train:1747
+++ reveal:train:3481
@@ -1,6 +1,6 @@
-static int parse_CDbPropSet ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
+static int parse_CDbPropSet ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
  int i , num ;
  e_guid_t guid ;
  struct GuidPropertySet * pset ;
  proto_item * item ;
  proto_tree * tree ;
@@ -28,10 +28,10 @@
  proto_item_append_text ( item , " Num: %d" , num ) ;
  for ( i = 0 ;
  i < num ;
  i ++ ) {
  offset = parse_padding ( tvb , offset , 4 , pad_tree , "aProp[%d]" , i ) ;
- offset = parse_CDbProp ( tvb , offset , tree , pad_tree , pset , "aProp[%d]" , i ) ;
+ offset = parse_CDbProp ( tvb , pinfo , offset , tree , pad_tree , pset , "aProp[%d]" , i ) ;
  }
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_1770_15695
- **IDs**: `reveal:train:1770` -> `reveal:train:15695` | **func**: `u_printf_octal_handler` | **project**: `chrome` | **sim**: 0.9853 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:1770
+++ reveal:train:15695
@@ -1,6 +1,7 @@
 static int32_t u_printf_octal_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  int64_t num = args [ 0 ] . int64Value ;
  UChar result [ UPRINTF_BUFFER_SIZE ] ;
  int32_t len = UPRINTF_BUFFER_SIZE ;
  if ( info -> fIsShort ) num &= UINT16_MAX ;
  else if ( ! info -> fIsLongLong ) num &= UINT32_MAX ;
```
