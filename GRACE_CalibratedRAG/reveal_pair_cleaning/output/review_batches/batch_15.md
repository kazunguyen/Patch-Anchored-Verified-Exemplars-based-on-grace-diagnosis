# ReVeal Stage 1 Candidates — Batch 15/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_11425_6605
- **IDs**: `reveal:train:11425` -> `reveal:train:6605` | **func**: `pimv1_print` | **project**: `debian` | **sim**: 0.9938 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:11425
+++ reveal:train:6605
@@ -47,10 +47,11 @@
  ND_PRINT ( ( ndo , " %s pref %d metric %d" , ( bp [ 20 ] & 0x80 ) ? "RP-tree" : "SPT" , EXTRACT_32BITS ( & bp [ 20 ] ) & 0x7fffffff , EXTRACT_32BITS ( & bp [ 24 ] ) ) ) ;
  break ;
  case PIMV1_TYPE_JOIN_PRUNE : case PIMV1_TYPE_GRAFT : case PIMV1_TYPE_GRAFT_ACK : if ( ndo -> ndo_vflag ) pimv1_join_prune_print ( ndo , & bp [ 8 ] , len - 8 ) ;
  break ;
  }
+ ND_TCHECK ( bp [ 4 ] ) ;
  if ( ( bp [ 4 ] >> 4 ) != 1 ) ND_PRINT ( ( ndo , " [v%d]" , bp [ 4 ] >> 4 ) ) ;
  return ;
  trunc : ND_PRINT ( ( ndo , "[|pim]" ) ) ;
  return ;
  }
```

## reveal_clean_11431_391
- **IDs**: `reveal:train:11431` -> `reveal:train:391` | **func**: `ucnv_UTF8FromUTF8` | **project**: `chrome` | **sim**: 0.9995 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void ucnv_UTF8FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV ucnv_UTF8FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:11431
+++ reveal:train:391
@@ -1,6 +1,6 @@
-static void ucnv_UTF8FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV ucnv_UTF8FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
  UConverter * utf8 ;
  const uint8_t * source , * sourceLimit ;
  uint8_t * target ;
  int32_t targetCapacity ;
  int32_t count ;
```

## reveal_clean_11541_12800
- **IDs**: `reveal:train:11541` -> `reveal:train:12800` | **func**: `h264_frame_start` | **project**: `chrome` | **sim**: 0.9894 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:11541
+++ reveal:train:12800
@@ -25,10 +25,13 @@
  pic -> recovered = 0 ;
  if ( ( ret = alloc_picture ( h , pic ) ) < 0 ) return ret ;
  if ( ! h -> frame_recovered && ! h -> avctx -> hwaccel && ! ( h -> avctx -> codec -> capabilities & CODEC_CAP_HWACCEL_VDPAU ) ) avpriv_color_frame ( & pic -> f , c ) ;
  h -> cur_pic_ptr = pic ;
  unref_picture ( h , & h -> cur_pic ) ;
+ if ( CONFIG_ERROR_RESILIENCE ) {
+ h -> er . cur_pic = NULL ;
+ }
  if ( ( ret = ref_picture ( h , & h -> cur_pic , h -> cur_pic_ptr ) ) < 0 ) return ret ;
  if ( CONFIG_ERROR_RESILIENCE ) {
  ff_er_frame_start ( & h -> er ) ;
  h -> er . last_pic = h -> er . next_pic = NULL ;
  }
```

## reveal_clean_11577_10801
- **IDs**: `reveal:train:11577` -> `reveal:train:10801` | **func**: `e1000e_write_packet_to_guest` | **project**: `debian` | **sim**: 0.9885 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:11577
+++ reveal:train:10801
@@ -22,10 +22,13 @@
  ;
  bool is_last = false ;
  desc_size = total_size - desc_offset ;
  if ( desc_size > core -> rx_desc_buf_size ) {
  desc_size = core -> rx_desc_buf_size ;
+ }
+ if ( e1000e_ring_empty ( core , rxi ) ) {
+ return ;
  }
  base = e1000e_ring_head_descr ( core , rxi ) ;
  pci_dma_read ( d , base , & desc , core -> rx_desc_len ) ;
  trace_e1000e_rx_descr ( rxi -> idx , base , core -> rx_desc_len ) ;
  e1000e_read_rx_descr ( core , desc , & ba ) ;
```

## reveal_clean_11598_16868
- **IDs**: `reveal:train:11598` -> `reveal:train:16868` | **func**: `offsetTOCEntryCount` | **project**: `chrome` | **sim**: 0.9892 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static uint32_t offsetTOCEntryCount ( const UDataMemory * pData )`
- **after_sig**: `static uint32_t U_CALLCONV offsetTOCEntryCount ( const UDataMemory * pData )`
```diff
--- reveal:train:11598
+++ reveal:train:16868
@@ -1,6 +1,6 @@
-static uint32_t offsetTOCEntryCount ( const UDataMemory * pData ) {
+static uint32_t U_CALLCONV offsetTOCEntryCount ( const UDataMemory * pData ) {
  int32_t retVal = 0 ;
  const UDataOffsetTOC * toc = ( UDataOffsetTOC * ) pData -> toc ;
  if ( toc != NULL ) {
  retVal = toc -> count ;
  }
```

## reveal_clean_11616_4456
- **IDs**: `reveal:train:11616` -> `reveal:train:4456` | **func**: `vp9_dec_build_inter_predictors_sb` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:11616
+++ reveal:train:4456
@@ -8,11 +8,11 @@
  const BLOCK_SIZE plane_bsize = get_plane_block_size ( bsize , & xd -> plane [ plane ] ) ;
  const int num_4x4_w = num_4x4_blocks_wide_lookup [ plane_bsize ] ;
  const int num_4x4_h = num_4x4_blocks_high_lookup [ plane_bsize ] ;
  const int bw = 4 * num_4x4_w ;
  const int bh = 4 * num_4x4_h ;
- if ( xd -> mi [ 0 ] -> mbmi . sb_type < BLOCK_8X8 ) {
+ if ( xd -> mi [ 0 ] . src_mi -> mbmi . sb_type < BLOCK_8X8 ) {
  int i = 0 , x , y ;
  assert ( bsize == BLOCK_8X8 ) ;
  for ( y = 0 ;
  y < num_4x4_h ;
  ++ y ) for ( x = 0 ;
```

## reveal_clean_11631_2453
- **IDs**: `reveal:train:11631` -> `reveal:train:2453` | **func**: `_UTF7FromUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9996 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF7FromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF7FromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:11631
+++ reveal:train:2453
@@ -1,6 +1,6 @@
-static void _UTF7FromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF7FromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const UChar * source , * sourceLimit ;
  uint8_t * target , * targetLimit ;
  int32_t * offsets ;
  int32_t length , targetCapacity , sourceIndex ;
```

## reveal_clean_11662_10108
- **IDs**: `reveal:train:11662` -> `reveal:train:10108` | **func**: `parse_CCoercionRestriction` | **project**: `debian` | **sim**: 0.9814 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CCoercionRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CCoercionRestriction * v , const char * fmt , ... )`
- **after_sig**: `static int parse_CCoercionRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CCoercionRestriction * v , con`
```diff
--- reveal:train:11662
+++ reveal:train:10108
@@ -1,6 +1,6 @@
-static int parse_CCoercionRestriction ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CCoercionRestriction * v , const char * fmt , ... ) {
+static int parse_CCoercionRestriction ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CCoercionRestriction * v , const char * fmt , ... ) {
  proto_tree * tree ;
  proto_item * item ;
  const char * txt ;
  va_list ap ;
  va_start ( ap , fmt ) ;
@@ -8,9 +8,9 @@
  va_end ( ap ) ;
  tree = proto_tree_add_subtree ( parent_tree , tvb , offset , 0 , ett_CCoercionRestriction , & item , txt ) ;
  v -> value = tvb_get_letohieee_float ( tvb , offset ) ;
  proto_tree_add_float ( tree , hf_mswsp_ccoercerestrict_value , tvb , offset , 4 , v -> value ) ;
  offset += 4 ;
- offset = parse_CRestriction ( tvb , offset , tree , pad_tree , & v -> child , "child" ) ;
+ offset = parse_CRestriction ( tvb , pinfo , offset , tree , pad_tree , & v -> child , "child" ) ;
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_11718_12329
- **IDs**: `reveal:train:11718` -> `reveal:train:12329` | **func**: `encode_block` | **project**: `chrome` | **sim**: 0.9983 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:11718
+++ reveal:train:12329
@@ -3,11 +3,11 @@
  MACROBLOCK * const x = args -> x ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
  struct optimize_ctx * const ctx = args -> ctx ;
  struct macroblock_plane * const p = & x -> plane [ plane ] ;
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  int i , j ;
  uint8_t * dst ;
  ENTROPY_CONTEXT * a , * l ;
  txfrm_block_to_raster_xy ( plane_bsize , tx_size , block , & i , & j ) ;
  dst = & pd -> dst . buf [ 4 * j * pd -> dst . stride + 4 * i ] ;
```

## reveal_clean_11774_8842
- **IDs**: `reveal:train:11774` -> `reveal:train:8842` | **func**: `token_continue` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:11774
+++ reveal:train:8842
@@ -1,9 +1,10 @@
 static int token_continue ( i_ctx_t * i_ctx_p , scanner_state * pstate , bool save ) {
  os_ptr op = osp ;
  int code ;
  ref token ;
+ make_null ( osp ) ;
  pop ( 1 ) ;
  again : code = gs_scan_token ( i_ctx_p , & token , pstate ) ;
  op = osp ;
  switch ( code ) {
  default : if ( code > 0 ) code = gs_note_error ( gs_error_syntaxerror ) ;
```

## reveal_clean_11776_11940
- **IDs**: `reveal:train:11776` -> `reveal:train:11940` | **func**: `get_table_structure` | **project**: `debian` | **sim**: 0.9981 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:11776
+++ reveal:train:11940
@@ -43,12 +43,12 @@
  if ( switch_character_set_results ( mysql , "binary" ) || mysql_query_with_error_report ( mysql , & result , buff ) || switch_character_set_results ( mysql , default_charset ) ) DBUG_RETURN ( 0 ) ;
  if ( path ) {
  if ( ! ( sql_file = open_sql_file_for_table ( table , O_WRONLY ) ) ) DBUG_RETURN ( 0 ) ;
  write_header ( sql_file , db ) ;
  }
- if ( strcmp ( table_type , "VIEW" ) == 0 ) print_comment ( sql_file , 0 , "\n--\n-- Temporary table structure for view %s\n--\n\n" , result_table ) ;
- else print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , result_table ) ;
+ if ( strcmp ( table_type , "VIEW" ) == 0 ) print_comment ( sql_file , 0 , "\n--\n-- Temporary table structure for view %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
+ else print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
  if ( opt_drop ) {
  if ( ! general_log_or_slow_log_tables ( db , table ) ) fprintf ( sql_file , "DROP TABLE IF EXISTS %s;
 \n" , opt_quoted_table ) ;
  check_io ( sql_file ) ;
  }
@@ -148,11 +148,11 @@
  if ( ! opt_no_create_info ) {
  if ( path ) {
  if ( ! ( sql_file = open_sql_file_for_table ( table , O_WRONLY ) ) ) DBUG_RETURN ( 0 ) ;
  write_header ( sql_file , db ) ;
  }
- print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , result_table ) ;
+ print_comment ( sql_file , 0 , "\n--\n-- Table structure for table %s\n--\n\n" , fix_for_comment ( result_table ) ) ;
  if ( opt_drop ) fprintf ( sql_file , "DROP TABLE IF EXISTS %s;
 \n" , result_table ) ;
  if ( ! opt_xml ) fprintf ( sql_file , "CREATE TABLE %s (\n" , result_table ) ;
  else print_xml_tag ( sql_file , "\t" , "\n" , "table_structure" , "name=" , table , NullS ) ;
  check_io ( sql_file ) ;
```

## reveal_clean_11820_17549
- **IDs**: `reveal:train:11820` -> `reveal:train:17549` | **func**: `checkPassword` | **project**: `debian` | **sim**: 0.9395 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:11820
+++ reveal:train:17549
@@ -1,11 +1,12 @@
 static PyObject * checkPassword ( PyObject * self , PyObject * args ) {
  const char * user = NULL ;
  const char * pswd = NULL ;
  const char * service = NULL ;
  const char * default_realm = NULL ;
+ const int verify = 1 ;
  int result = 0 ;
- if ( ! PyArg_ParseTuple ( args , "ssss" , & user , & pswd , & service , & default_realm ) ) return NULL ;
- result = authenticate_user_krb5pwd ( user , pswd , service , default_realm ) ;
+ if ( ! PyArg_ParseTuple ( args , "ssssb" , & user , & pswd , & service , & default_realm , & verify ) ) return NULL ;
+ result = authenticate_user_krb5pwd ( user , pswd , service , default_realm , verify ) ;
  if ( result ) return Py_INCREF ( Py_True ) , Py_True ;
  else return NULL ;
  }
```

## reveal_clean_11828_16833
- **IDs**: `reveal:train:11828` -> `reveal:train:16833` | **func**: `vp9_setup_in_frame_q_adj` | **project**: `chrome` | **sim**: 0.9855 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:11828
+++ reveal:train:16833
@@ -2,11 +2,11 @@
  VP9_COMMON * const cm = & cpi -> common ;
  struct segmentation * const seg = & cm -> seg ;
  vp9_clear_system_state ( ) ;
  if ( cm -> frame_type == KEY_FRAME || cpi -> refresh_alt_ref_frame || ( cpi -> refresh_golden_frame && ! cpi -> rc . is_src_frame_alt_ref ) ) {
  int segment ;
- const int aq_strength = get_aq_c_strength ( cm -> base_qindex ) ;
+ const int aq_strength = get_aq_c_strength ( cm -> base_qindex , cm -> bit_depth ) ;
  const int active_segments = aq_c_active_segments [ aq_strength ] ;
  vpx_memset ( cpi -> segmentation_map , 0 , cm -> mi_rows * cm -> mi_cols ) ;
  vpx_memset ( cpi -> complexity_map , 0 , cm -> mi_rows * cm -> mi_cols ) ;
  vp9_clearall_segfeatures ( seg ) ;
  if ( cpi -> rc . sb64_target_rate < 256 ) {
@@ -17,11 +17,11 @@
  seg -> abs_delta = SEGMENT_DELTADATA ;
  vp9_disable_segfeature ( seg , 0 , SEG_LVL_ALT_Q ) ;
  for ( segment = 1 ;
  segment < active_segments ;
  ++ segment ) {
- int qindex_delta = vp9_compute_qdelta_by_rate ( & cpi -> rc , cm -> frame_type , cm -> base_qindex , aq_c_q_adj_factor [ aq_strength ] [ segment ] ) ;
+ int qindex_delta = vp9_compute_qdelta_by_rate ( & cpi -> rc , cm -> frame_type , cm -> base_qindex , aq_c_q_adj_factor [ aq_strength ] [ segment ] , cm -> bit_depth ) ;
  if ( ( cm -> base_qindex != 0 ) && ( ( cm -> base_qindex + qindex_delta ) == 0 ) ) {
  qindex_delta = - cm -> base_qindex + 1 ;
  }
  if ( ( cm -> base_qindex + qindex_delta ) > 0 ) {
  vp9_enable_segfeature ( seg , segment , SEG_LVL_ALT_Q ) ;
```

## reveal_clean_11869_5935
- **IDs**: `reveal:train:11869` -> `reveal:train:5935` | **func**: `com_use` | **project**: `debian` | **sim**: 0.9961 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:11869
+++ reveal:train:5935
@@ -1,11 +1,11 @@
 static int com_use ( String * buffer __attribute__ ( ( unused ) ) , char * line ) {
  char * tmp , buff [ FN_REFLEN + 1 ] ;
  int select_db ;
  bzero ( buff , sizeof ( buff ) ) ;
  strmake_buf ( buff , line ) ;
- tmp = get_arg ( buff , 0 ) ;
+ tmp = get_arg ( buff , GET ) ;
  if ( ! tmp || ! * tmp ) {
  put_info ( "USE must be followed by a database name" , INFO_ERROR ) ;
  return 0 ;
  }
  get_current_db ( ) ;
```

## reveal_clean_11914_10157
- **IDs**: `reveal:train:11914` -> `reveal:train:10157` | **func**: `cpu_get_icount` | **project**: `debian` | **sim**: 0.8889 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:11914
+++ reveal:train:10157
@@ -1,10 +1,11 @@
 int64_t cpu_get_icount ( void ) {
  int64_t icount ;
- CPUArchState * env = cpu_single_env ;
+ CPUState * cpu = current_cpu ;
  icount = qemu_icount ;
- if ( env ) {
+ if ( cpu ) {
+ CPUArchState * env = cpu -> env_ptr ;
  if ( ! can_do_io ( env ) ) {
  fprintf ( stderr , "Bad clock read\n" ) ;
  }
  icount -= ( env -> icount_decr . u16 . low + env -> icount_extra ) ;
  }
```

## reveal_clean_11917_4986
- **IDs**: `reveal:train:11917` -> `reveal:train:4986` | **func**: `adjust_arnr_filter` | **project**: `chrome` | **sim**: 0.9814 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:11917
+++ reveal:train:4986
@@ -7,12 +7,12 @@
  if ( frames_fwd > frames_after_arf ) frames_fwd = frames_after_arf ;
  if ( frames_fwd > distance ) frames_fwd = distance ;
  frames_bwd = frames_fwd ;
  if ( frames_bwd < distance ) frames_bwd += ( oxcf -> arnr_max_frames + 1 ) & 0x1 ;
  frames = frames_bwd + 1 + frames_fwd ;
- if ( cpi -> common . current_video_frame > 1 ) q = ( ( int ) vp9_convert_qindex_to_q ( cpi -> rc . avg_frame_qindex [ INTER_FRAME ] ) ) ;
- else q = ( ( int ) vp9_convert_qindex_to_q ( cpi -> rc . avg_frame_qindex [ KEY_FRAME ] ) ) ;
+ if ( cpi -> common . current_video_frame > 1 ) q = ( ( int ) vp9_convert_qindex_to_q ( cpi -> rc . avg_frame_qindex [ INTER_FRAME ] , cpi -> common . bit_depth ) ) ;
+ else q = ( ( int ) vp9_convert_qindex_to_q ( cpi -> rc . avg_frame_qindex [ KEY_FRAME ] , cpi -> common . bit_depth ) ) ;
  if ( q > 16 ) {
  strength = oxcf -> arnr_strength ;
  }
  else {
  strength = oxcf -> arnr_strength - ( ( 16 - q ) / 2 ) ;
```

## reveal_clean_11918_5674
- **IDs**: `reveal:train:11918` -> `reveal:train:5674` | **func**: `rd_sbuv_dcpred` | **project**: `chrome` | **sim**: 0.9916 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:11918
+++ reveal:train:5674
@@ -1,8 +1,8 @@
 static int64_t rd_sbuv_dcpred ( const VP9_COMP * cpi , MACROBLOCK * x , int * rate , int * rate_tokenonly , int64_t * distortion , int * skippable , BLOCK_SIZE bsize ) {
  const VP9_COMMON * cm = & cpi -> common ;
  int64_t unused ;
- x -> e_mbd . mi [ 0 ] -> mbmi . uv_mode = DC_PRED ;
+ x -> e_mbd . mi [ 0 ] . src_mi -> mbmi . uv_mode = DC_PRED ;
  super_block_uvrd ( cpi , x , rate_tokenonly , distortion , skippable , & unused , bsize , INT64_MAX ) ;
  * rate = * rate_tokenonly + cpi -> intra_uv_mode_cost [ cm -> frame_type ] [ DC_PRED ] ;
  return RDCOST ( x -> rdmult , x -> rddiv , * rate , * distortion ) ;
  }
```

## reveal_clean_11928_4923
- **IDs**: `reveal:train:11928` -> `reveal:train:4923` | **func**: `dissect_diameter_base_framed_ipv6_prefix` | **project**: `debian` | **sim**: 0.9453 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:11928
+++ reveal:train:4923
@@ -1,18 +1,22 @@
 static int dissect_diameter_base_framed_ipv6_prefix ( tvbuff_t * tvb , packet_info * pinfo _U_ , proto_tree * tree , void * data ) {
  diam_sub_dis_t * diam_sub_dis = ( diam_sub_dis_t * ) data ;
  guint8 prefix_len , prefix_len_bytes ;
+ proto_item * pi ;
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_reserved , tvb , 0 , 1 , ENC_BIG_ENDIAN ) ;
- proto_tree_add_item ( tree , hf_framed_ipv6_prefix_length , tvb , 1 , 1 , ENC_BIG_ENDIAN ) ;
+ pi = proto_tree_add_item ( tree , hf_framed_ipv6_prefix_length , tvb , 1 , 1 , ENC_BIG_ENDIAN ) ;
  prefix_len = tvb_get_guint8 ( tvb , 1 ) ;
+ if ( prefix_len > 128 ) {
+ expert_add_info ( pinfo , pi , & ei_diameter_invalid_ipv6_prefix_len ) ;
+ }
  prefix_len_bytes = prefix_len / 8 ;
  if ( prefix_len % 8 ) prefix_len_bytes ++ ;
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_bytes , tvb , 2 , prefix_len_bytes , ENC_NA ) ;
  if ( prefix_len_bytes == 16 ) {
  proto_tree_add_item ( tree , hf_framed_ipv6_prefix_ipv6 , tvb , 2 , prefix_len_bytes , ENC_NA ) ;
  }
- else {
+ else if ( prefix_len_bytes < 16 ) {
  struct e_in6_addr value ;
  address addr ;
  memset ( & value . bytes , 0 , sizeof ( value ) ) ;
  tvb_memcpy ( tvb , ( guint8 * ) & value . bytes , 2 , prefix_len_bytes ) ;
  value . bytes [ prefix_len_bytes ] = value . bytes [ prefix_len_bytes ] & ( 0xff << ( prefix_len % 8 ) ) ;
```

## reveal_clean_11963_9522
- **IDs**: `reveal:train:11963` -> `reveal:train:9522` | **func**: `encode_frame_internal` | **project**: `chrome` | **sim**: 0.9899 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:11963
+++ reveal:train:9522
@@ -2,12 +2,12 @@
  SPEED_FEATURES * const sf = & cpi -> sf ;
  RD_OPT * const rd_opt = & cpi -> rd ;
  MACROBLOCK * const x = & cpi -> mb ;
  VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- xd -> mi = cm -> mi_grid_visible ;
- xd -> mi [ 0 ] = cm -> mi ;
+ xd -> mi = cm -> mi ;
+ xd -> mi [ 0 ] . src_mi = & xd -> mi [ 0 ] ;
  vp9_zero ( cm -> counts ) ;
  vp9_zero ( cpi -> coef_counts ) ;
  vp9_zero ( rd_opt -> comp_pred_diff ) ;
  vp9_zero ( rd_opt -> filter_diff ) ;
  vp9_zero ( rd_opt -> tx_select_diff ) ;
```

## reveal_clean_11971_12748
- **IDs**: `reveal:train:11971` -> `reveal:train:12748` | **func**: `_UTF16GetNextUChar` | **project**: `chrome` | **sim**: 0.9903 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 _UTF16GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static UChar32 U_CALLCONV _UTF16GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:11971
+++ reveal:train:12748
@@ -1,6 +1,6 @@
-static UChar32 _UTF16GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static UChar32 U_CALLCONV _UTF16GetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  switch ( pArgs -> converter -> mode ) {
  case 8 : return _UTF16BEGetNextUChar ( pArgs , pErrorCode ) ;
  case 9 : return _UTF16LEGetNextUChar ( pArgs , pErrorCode ) ;
  default : return UCNV_GET_NEXT_UCHAR_USE_TO_U ;
  }
```

## reveal_clean_11984_4300
- **IDs**: `reveal:train:11984` -> `reveal:train:4300` | **func**: `_UTF16BEReset` | **project**: `chrome` | **sim**: 0.9927 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF16BEReset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _UTF16BEReset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:11984
+++ reveal:train:4300
@@ -1,6 +1,6 @@
-static void _UTF16BEReset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _UTF16BEReset ( UConverter * cnv , UConverterResetChoice choice ) {
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  if ( UCNV_GET_VERSION ( cnv ) == 0 ) {
  cnv -> mode = 8 ;
  }
  else {
```

## reveal_clean_12017_2999
- **IDs**: `reveal:train:12017` -> `reveal:train:2999` | **func**: `fill_colmap` | **project**: `debian` | **sim**: 0.9969 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:12017
+++ reveal:train:2999
@@ -15,11 +15,11 @@
  if ( ! interl ) poc |= 3 ;
  else if ( interl && ( poc & 3 ) == 3 ) poc = ( poc & ~ 3 ) + rfield + 1 ;
  for ( j = start ;
  j < end ;
  j ++ ) {
- if ( 4 * h -> ref_list [ 0 ] [ j ] . frame_num + ( h -> ref_list [ 0 ] [ j ] . f . reference & 3 ) == poc ) {
+ if ( 4 * h -> ref_list [ 0 ] [ j ] . frame_num + ( h -> ref_list [ 0 ] [ j ] . reference & 3 ) == poc ) {
  int cur_ref = mbafi ? ( j - 16 ) ^ field : j ;
  if ( ref1 -> mbaff ) map [ list ] [ 2 * old_ref + ( rfield ^ field ) + 16 ] = cur_ref ;
  if ( rfield == field || ! interl ) map [ list ] [ old_ref ] = cur_ref ;
  break ;
  }
```

## reveal_clean_12024_9876
- **IDs**: `reveal:train:12024` -> `reveal:train:9876` | **func**: `ohci_service_iso_td` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:12024
+++ reveal:train:9876
@@ -16,11 +16,11 @@
  uint32_t start_addr , end_addr ;
  addr = ed -> head & OHCI_DPTR_MASK ;
  if ( ohci_read_iso_td ( ohci , addr , & iso_td ) ) {
  trace_usb_ohci_iso_td_read_failed ( addr ) ;
  ohci_die ( ohci ) ;
- return 0 ;
+ return 1 ;
  }
  starting_frame = OHCI_BM ( iso_td . flags , TD_SF ) ;
  frame_count = OHCI_BM ( iso_td . flags , TD_FC ) ;
  relative_frame_number = USUB ( ohci -> frame_number , starting_frame ) ;
  trace_usb_ohci_iso_td_head ( ed -> head & OHCI_DPTR_MASK , ed -> tail & OHCI_DPTR_MASK , iso_td . flags , iso_td . bp , iso_td . next , iso_td . be , ohci -> frame_number , starting_frame , frame_count , relative_frame_number ) ;
```

## reveal_clean_12071_16413
- **IDs**: `reveal:train:12071` -> `reveal:train:16413` | **func**: `handle__publish` | **project**: `debian` | **sim**: 0.9815 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (bounds_check)
```diff
--- reveal:train:12071
+++ reveal:train:16413
@@ -23,10 +23,14 @@
  return 1 ;
  }
  retain = ( header & 0x01 ) ;
  if ( packet__read_string ( & context -> in_packet , & topic , & slen ) ) return 1 ;
  if ( ! slen ) {
+ mosquitto__free ( topic ) ;
+ return 1 ;
+ }
+ if ( mosquitto_validate_utf8 ( topic , slen ) != MOSQ_ERR_SUCCESS ) {
  mosquitto__free ( topic ) ;
  return 1 ;
  }
  # ifdef WITH_BRIDGE if ( context -> bridge && context -> bridge -> topics && context -> bridge -> topic_remapping ) {
  for ( i = 0 ;
@@ -67,14 +71,10 @@
  }
  }
  }
  }
  # endif if ( mosquitto_pub_topic_check ( topic ) != MOSQ_ERR_SUCCESS ) {
- mosquitto__free ( topic ) ;
- return 1 ;
- }
- if ( mosquitto_validate_utf8 ( topic , strlen ( topic ) ) != MOSQ_ERR_SUCCESS ) {
  mosquitto__free ( topic ) ;
  return 1 ;
  }
  if ( qos > 0 ) {
  if ( packet__read_uint16 ( & context -> in_packet , & mid ) ) {
```

## reveal_clean_12100_18174
- **IDs**: `reveal:train:12100` -> `reveal:train:18174` | **func**: `erase_screen` | **project**: `debian` | **sim**: 0.9733 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:12100
+++ reveal:train:18174
@@ -1,8 +1,8 @@
 static void erase_screen ( AVCodecContext * avctx ) {
  AnsiContext * s = avctx -> priv_data ;
  int i ;
  for ( i = 0 ;
  i < avctx -> height ;
- i ++ ) memset ( s -> frame . data [ 0 ] + i * s -> frame . linesize [ 0 ] , DEFAULT_BG_COLOR , avctx -> width ) ;
+ i ++ ) memset ( s -> frame -> data [ 0 ] + i * s -> frame -> linesize [ 0 ] , DEFAULT_BG_COLOR , avctx -> width ) ;
  s -> x = s -> y = 0 ;
  }
```

## reveal_clean_12102_13450
- **IDs**: `reveal:train:12102` -> `reveal:train:13450` | **func**: `set_partial_b64x64_partition` | **project**: `chrome` | **sim**: 0.9805 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void set_partial_b64x64_partition ( MODE_INFO * mi , int mis , int bh_in , int bw_in , int row8x8_remaining , int col8x8_remaining , BLOCK_SIZE bsize , MODE_INFO * * mi_8x8 `
- **after_sig**: `static void set_partial_b64x64_partition ( MODE_INFO * mi , int mis , int bh_in , int bw_in , int row8x8_remaining , int col8x8_remaining , BLOCK_SIZE bsize , MODE_INFO * mi_8x8 )`
```diff
--- reveal:train:12102
+++ reveal:train:13450
@@ -1,16 +1,16 @@
-static void set_partial_b64x64_partition ( MODE_INFO * mi , int mis , int bh_in , int bw_in , int row8x8_remaining , int col8x8_remaining , BLOCK_SIZE bsize , MODE_INFO * * mi_8x8 ) {
+static void set_partial_b64x64_partition ( MODE_INFO * mi , int mis , int bh_in , int bw_in , int row8x8_remaining , int col8x8_remaining , BLOCK_SIZE bsize , MODE_INFO * mi_8x8 ) {
  int bh = bh_in ;
  int r , c ;
  for ( r = 0 ;
  r < MI_BLOCK_SIZE ;
  r += bh ) {
  int bw = bw_in ;
  for ( c = 0 ;
  c < MI_BLOCK_SIZE ;
  c += bw ) {
  const int index = r * mis + c ;
- mi_8x8 [ index ] = mi + index ;
- mi_8x8 [ index ] -> mbmi . sb_type = find_partition_size ( bsize , row8x8_remaining - r , col8x8_remaining - c , & bh , & bw ) ;
+ mi_8x8 [ index ] . src_mi = mi + index ;
+ mi_8x8 [ index ] . src_mi -> mbmi . sb_type = find_partition_size ( bsize , row8x8_remaining - r , col8x8_remaining - c , & bh , & bw ) ;
  }
  }
  }
```

## reveal_clean_12117_3018
- **IDs**: `reveal:train:12117` -> `reveal:train:3018` | **func**: `vc1_decode_b_mb_intfi` | **project**: `debian` | **sim**: 0.9961 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:12117
+++ reveal:train:3018
@@ -17,15 +17,15 @@
  mquant = v -> pq ;
  s -> mb_intra = 0 ;
  idx_mbmode = get_vlc2 ( gb , v -> mbmode_vlc -> table , VC1_IF_MBMODE_VLC_BITS , 2 ) ;
  if ( idx_mbmode <= 1 ) {
  s -> mb_intra = v -> is_intra [ s -> mb_x ] = 1 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 0 ] = 0 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 1 ] = 0 ;
- s -> current_picture . f . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_INTRA ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 0 ] = 0 ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] ] [ 1 ] = 0 ;
+ s -> current_picture . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_INTRA ;
  GET_MQUANT ( ) ;
- s -> current_picture . f . qscale_table [ mb_pos ] = mquant ;
+ s -> current_picture . qscale_table [ mb_pos ] = mquant ;
  s -> y_dc_scale = s -> y_dc_scale_table [ mquant ] ;
  s -> c_dc_scale = s -> c_dc_scale_table [ mquant ] ;
  v -> s . ac_pred = v -> acpred_plane [ mb_pos ] = get_bits1 ( gb ) ;
  mb_has_coeffs = idx_mbmode & 1 ;
  if ( mb_has_coeffs ) cbp = 1 + get_vlc2 ( & v -> s . gb , v -> cbpcy_vlc -> table , VC1_ICBPCY_VLC_BITS , 2 ) ;
@@ -51,11 +51,11 @@
  s -> dsp . put_signed_pixels_clamped ( s -> block [ i ] , s -> dest [ dst_idx ] + off , ( i & 4 ) ? s -> uvlinesize : s -> linesize ) ;
  }
  }
  else {
  s -> mb_intra = v -> is_intra [ s -> mb_x ] = 0 ;
- s -> current_picture . f . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_16x16 ;
+ s -> current_picture . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_16x16 ;
  for ( i = 0 ;
  i < 6 ;
  i ++ ) v -> mb_type [ 0 ] [ s -> block_index [ i ] ] = 0 ;
  if ( v -> fmb_is_raw ) fwd = v -> forward_mb_plane [ mb_pos ] = get_bits1 ( gb ) ;
  else fwd = v -> forward_mb_plane [ mb_pos ] ;
@@ -112,11 +112,11 @@
  }
  if ( mb_has_coeffs ) cbp = 1 + get_vlc2 ( & v -> s . gb , v -> cbpcy_vlc -> table , VC1_CBPCY_P_VLC_BITS , 2 ) ;
  if ( cbp ) {
  GET_MQUANT ( ) ;
  }
- s -> current_picture . f . qscale_table [ mb_pos ] = mquant ;
+ s -> current_picture . qscale_table [ mb_pos ] = mquant ;
  if ( ! v -> ttmbf && cbp ) {
  ttmb = get_vlc2 ( gb , ff_vc1_ttmb_vlc [ v -> tt_index ] . table , VC1_TTMB_VLC_BITS , 2 ) ;
  }
  dst_idx = 0 ;
  for ( i = 0 ;
```

## reveal_clean_12128_17772
- **IDs**: `reveal:train:12128` -> `reveal:train:17772` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9572 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:12128
+++ reveal:train:17772
@@ -1,22 +1,20 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  WNV1Context * const l = avctx -> priv_data ;
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
- AVFrame * const p = & l -> pic ;
+ AVFrame * const p = data ;
  unsigned char * Y , * U , * V ;
  int i , j , ret ;
  int prev_y = 0 , prev_u = 0 , prev_v = 0 ;
  uint8_t * rbuf ;
  rbuf = av_malloc ( buf_size + FF_INPUT_BUFFER_PADDING_SIZE ) ;
  if ( ! rbuf ) {
  av_log ( avctx , AV_LOG_ERROR , "Cannot allocate temporary buffer\n" ) ;
  return AVERROR ( ENOMEM ) ;
  }
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  av_free ( rbuf ) ;
  return ret ;
  }
  p -> key_frame = 1 ;
@@ -53,9 +51,8 @@
  Y += p -> linesize [ 0 ] ;
  U += p -> linesize [ 1 ] ;
  V += p -> linesize [ 2 ] ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = l -> pic ;
  av_free ( rbuf ) ;
  return buf_size ;
  }
```

## reveal_clean_12170_5696
- **IDs**: `reveal:train:12170` -> `reveal:train:5696` | **func**: `vp9_idct8x8_64_add_c` | **project**: `chrome` | **sim**: 0.9765 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct8x8_64_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_idct8x8_64_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:12170
+++ reveal:train:5696
@@ -1,10 +1,10 @@
-void vp9_idct8x8_64_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
- int16_t out [ 8 * 8 ] ;
- int16_t * outptr = out ;
+void vp9_idct8x8_64_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
+ tran_low_t out [ 8 * 8 ] ;
+ tran_low_t * outptr = out ;
  int i , j ;
- int16_t temp_in [ 8 ] , temp_out [ 8 ] ;
+ tran_low_t temp_in [ 8 ] , temp_out [ 8 ] ;
  for ( i = 0 ;
  i < 8 ;
  ++ i ) {
  idct8 ( input , outptr ) ;
  input += 8 ;
```

## reveal_clean_12179_9069
- **IDs**: `reveal:train:12179` -> `reveal:train:9069` | **func**: `config_connection_input` | **project**: `debian` | **sim**: 0.9284 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:12179
+++ reveal:train:9069
@@ -20,7 +20,10 @@
  while ( ( args = config_connection_next_line ( conn ) ) != NULL ) {
  if ( args [ 0 ] == NULL ) continue ;
  if ( strcmp ( args [ 0 ] , "REQ" ) == 0 ) {
  if ( config_connection_request ( conn , args + 1 ) < 0 ) break ;
  }
+ if ( strcmp ( args [ 0 ] , "FILTERS" ) == 0 ) {
+ if ( config_filters_request ( conn ) < 0 ) break ;
  }
  }
+ }
```

## reveal_clean_12188_6037
- **IDs**: `reveal:train:12188` -> `reveal:train:6037` | **func**: `rd_pick_intra_sub_8x8_y_mode` | **project**: `chrome` | **sim**: 0.9922 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:12188
+++ reveal:train:6037
@@ -1,12 +1,12 @@
 static int64_t rd_pick_intra_sub_8x8_y_mode ( VP9_COMP * cpi , MACROBLOCK * mb , int * rate , int * rate_y , int64_t * distortion , int64_t best_rd ) {
  int i , j ;
  const MACROBLOCKD * const xd = & mb -> e_mbd ;
- MODE_INFO * const mic = xd -> mi [ 0 ] ;
- const MODE_INFO * above_mi = xd -> mi [ - xd -> mi_stride ] ;
- const MODE_INFO * left_mi = xd -> left_available ? xd -> mi [ - 1 ] : NULL ;
- const BLOCK_SIZE bsize = xd -> mi [ 0 ] -> mbmi . sb_type ;
+ MODE_INFO * const mic = xd -> mi [ 0 ] . src_mi ;
+ const MODE_INFO * above_mi = xd -> mi [ - xd -> mi_stride ] . src_mi ;
+ const MODE_INFO * left_mi = xd -> left_available ? xd -> mi [ - 1 ] . src_mi : NULL ;
+ const BLOCK_SIZE bsize = xd -> mi [ 0 ] . src_mi -> mbmi . sb_type ;
  const int num_4x4_blocks_wide = num_4x4_blocks_wide_lookup [ bsize ] ;
  const int num_4x4_blocks_high = num_4x4_blocks_high_lookup [ bsize ] ;
  int idx , idy ;
  int cost = 0 ;
  int64_t total_distortion = 0 ;
```

## reveal_clean_12213_627
- **IDs**: `reveal:train:12213` -> `reveal:train:627` | **func**: `do_exec` | **project**: `debian` | **sim**: 0.9843 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:12213
+++ reveal:train:627
@@ -18,12 +18,11 @@
  if ( builtin_echo [ 0 ] && strncmp ( cmd , "echo" , 4 ) == 0 ) {
  replace ( & ds_cmd , "echo" , 4 , builtin_echo , strlen ( builtin_echo ) ) ;
  }
  # ifdef __WIN__ # ifndef USE_CYGWIN while ( replace ( & ds_cmd , "/devull" , 9 , "NUL" , 3 ) == 0 ) ;
  while ( replace ( & ds_cmd , ">&-" , 3 , ">&4" , 3 ) == 0 ) ;
- # endif # endif while ( replace ( & ds_cmd , "\n" , 1 , " " , 1 ) == 0 ) ;
- DBUG_PRINT ( "info" , ( "Executing '%s' as '%s'" , command -> first_argument , ds_cmd . str ) ) ;
+ # endif # endif DBUG_PRINT ( "info" , ( "Executing '%s' as '%s'" , command -> first_argument , ds_cmd . str ) ) ;
  if ( ! ( res_file = my_popen ( & ds_cmd , "r" ) ) ) {
  dynstr_free ( & ds_cmd ) ;
  if ( command -> abort_on_error ) report_or_die ( "popen(\"%s\", \"r\") failed" , command -> first_argument ) ;
  return ;
  }
```

## reveal_clean_12216_16340
- **IDs**: `reveal:train:12216` -> `reveal:train:16340` | **func**: `parse_content_type` | **project**: `debian` | **sim**: 0.9697 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:12216
+++ reveal:train:16340
@@ -4,6 +4,7 @@
  rfc822_parser_init ( & parser , hdr -> full_value , hdr -> full_value_len , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  content_type = t_str_new ( 64 ) ;
  ( void ) rfc822_parse_content_type ( & parser , content_type ) ;
  ctx -> content_type_text = strncasecmp ( str_c ( content_type ) , "text/" , 5 ) == 0 || strncasecmp ( str_c ( content_type ) , "message/" , 8 ) == 0 ;
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## reveal_clean_12233_16949
- **IDs**: `reveal:train:12233` -> `reveal:train:16949` | **func**: `pathToFullPath` | **project**: `chrome` | **sim**: 0.9908 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (cast_added)
```diff
--- reveal:train:12233
+++ reveal:train:16949
@@ -3,11 +3,11 @@
  int32_t newLength ;
  char * fullPath ;
  int32_t n ;
  length = ( uint32_t ) ( uprv_strlen ( path ) + 1 ) ;
  newLength = ( length + 1 + ( int32_t ) uprv_strlen ( source ) ) ;
- fullPath = uprv_malloc ( newLength ) ;
+ fullPath = ( char * ) uprv_malloc ( newLength ) ;
  if ( source != NULL ) {
  uprv_strcpy ( fullPath , source ) ;
  uprv_strcat ( fullPath , U_FILE_SEP_STRING ) ;
  }
  else {
```

## reveal_clean_12254_13331
- **IDs**: `reveal:train:12254` -> `reveal:train:13331` | **func**: `vp9_iwht4x4_1_add_c` | **project**: `chrome` | **sim**: 0.9757 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_iwht4x4_1_add_c ( const int16_t * in , uint8_t * dest , int dest_stride )`
- **after_sig**: `void vp9_iwht4x4_1_add_c ( const tran_low_t * in , uint8_t * dest , int dest_stride )`
```diff
--- reveal:train:12254
+++ reveal:train:13331
@@ -1,11 +1,11 @@
-void vp9_iwht4x4_1_add_c ( const int16_t * in , uint8_t * dest , int dest_stride ) {
+void vp9_iwht4x4_1_add_c ( const tran_low_t * in , uint8_t * dest , int dest_stride ) {
  int i ;
- int a1 , e1 ;
- int16_t tmp [ 4 ] ;
- const int16_t * ip = in ;
- int16_t * op = tmp ;
+ tran_high_t a1 , e1 ;
+ tran_low_t tmp [ 4 ] ;
+ const tran_low_t * ip = in ;
+ tran_low_t * op = tmp ;
  a1 = ip [ 0 ] >> UNIT_QUANT_SHIFT ;
  e1 = a1 >> 1 ;
  a1 -= e1 ;
  op [ 0 ] = a1 ;
  op [ 1 ] = op [ 2 ] = op [ 3 ] = e1 ;
```
