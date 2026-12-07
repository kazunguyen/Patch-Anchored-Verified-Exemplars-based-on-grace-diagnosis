# ReVeal Stage 1 Candidates — Batch 18/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_13788_13954
- **IDs**: `reveal:train:13788` -> `reveal:train:13954` | **func**: `mss1_decode_frame` | **project**: `debian` | **sim**: 0.9174 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13788
+++ reveal:train:13954
@@ -7,13 +7,11 @@
  ArithCoder acoder ;
  int pal_changed = 0 ;
  int ret ;
  init_get_bits ( & gb , buf , buf_size * 8 ) ;
  arith_init ( & acoder , & gb ) ;
- ctx -> pic . reference = 3 ;
- ctx -> pic . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_READABLE | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & ctx -> pic ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & ctx -> pic ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  c -> pal_pic = ctx -> pic . data [ 0 ] + ctx -> pic . linesize [ 0 ] * ( avctx -> height - 1 ) ;
  c -> pal_stride = - ctx -> pic . linesize [ 0 ] ;
@@ -32,9 +30,9 @@
  }
  c -> corrupted = ff_mss12_decode_rect ( & ctx -> sc , & acoder , 0 , 0 , avctx -> width , avctx -> height ) ;
  if ( c -> corrupted ) return AVERROR_INVALIDDATA ;
  memcpy ( ctx -> pic . data [ 1 ] , c -> pal , AVPALETTE_SIZE ) ;
  ctx -> pic . palette_has_changed = pal_changed ;
+ if ( ( ret = av_frame_ref ( data , & ctx -> pic ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = ctx -> pic ;
  return buf_size ;
  }
```

## reveal_clean_13802_3887
- **IDs**: `reveal:train:13802` -> `reveal:train:3887` | **func**: `hb_face_create` | **project**: `chrome` | **sim**: 0.9453 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13802
+++ reveal:train:3887
@@ -1,8 +1,8 @@
 hb_face_t * hb_face_create ( hb_blob_t * blob , unsigned int index ) {
  hb_face_t * face ;
- if ( unlikely ( ! blob || ! hb_blob_get_length ( blob ) ) ) return hb_face_get_empty ( ) ;
+ if ( unlikely ( ! blob ) ) blob = hb_blob_get_empty ( ) ;
  hb_face_for_data_closure_t * closure = _hb_face_for_data_closure_create ( OT : : Sanitizer < OT : : OpenTypeFontFile > : : sanitize ( hb_blob_reference ( blob ) ) , index ) ;
  if ( unlikely ( ! closure ) ) return hb_face_get_empty ( ) ;
  face = hb_face_create_for_tables ( _hb_face_for_data_reference_table , closure , ( hb_destroy_func_t ) _hb_face_for_data_closure_destroy ) ;
  hb_face_set_index ( face , index ) ;
  return face ;
```

## reveal_clean_13841_333
- **IDs**: `reveal:train:13841` -> `reveal:train:333` | **func**: `decode` | **project**: `debian` | **sim**: 0.9937 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:13841
+++ reveal:train:333
@@ -25,28 +25,28 @@
  else {
  unsigned int backref = get_bits ( & ctx -> gb , 4 ) ;
  int index = ( ctx -> cur_index + backref ) & 15 ;
  uint8_t * p = ctx -> flipped_ptrs [ index ] . data [ 0 ] ;
  if ( index != ctx -> cur_index && p ) {
- ff_thread_await_progress ( & ctx -> buf_ptrs [ index ] , cur_row , 0 ) ;
+ ff_thread_await_progress ( & ctx -> frames [ index ] , cur_row , 0 ) ;
  p += src - ctx -> flipped_ptrs [ ctx -> prev_index ] . data [ plane ] ;
  ctx -> dsp . put_pixels_tab [ 1 ] [ 0 ] ( dst , p , stride , 8 ) ;
  }
  else {
  av_log ( ctx -> avctx , AV_LOG_ERROR , "No such backreference! Buggy sample.\n" ) ;
  }
  }
  }
  else {
- ff_thread_await_progress ( & ctx -> buf_ptrs [ ctx -> prev_index ] , cur_row , 0 ) ;
+ ff_thread_await_progress ( & ctx -> frames [ ctx -> prev_index ] , cur_row , 0 ) ;
  ctx -> dsp . put_pixels_tab [ 1 ] [ 0 ] ( dst , src , stride , 8 ) ;
  }
  src += 8 ;
  dst += 8 ;
  }
  src += ( stride - ctx -> num_hblocks [ plane ] ) << 3 ;
  dst += ( stride - ctx -> num_hblocks [ plane ] ) << 3 ;
- ff_thread_report_progress ( & ctx -> buf_ptrs [ ctx -> cur_index ] , cur_row ++ , 0 ) ;
+ ff_thread_report_progress ( & ctx -> frames [ ctx -> cur_index ] , cur_row ++ , 0 ) ;
  }
  }
  return 0 ;
  }
```

## reveal_clean_13897_1915
- **IDs**: `reveal:train:13897` -> `reveal:train:1915` | **func**: `zsethalftone5` | **project**: `debian` | **sim**: 0.9839 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13897
+++ reveal:train:1915
@@ -11,18 +11,23 @@
  ref sprocs [ GS_CLIENT_COLOR_MAX_COMPONENTS + 1 ] ;
  ref tprocs [ GS_CLIENT_COLOR_MAX_COMPONENTS + 1 ] ;
  gs_memory_t * mem ;
  uint edepth = ref_stack_count ( & e_stack ) ;
  int npop = 2 ;
- int dict_enum = dict_first ( op ) ;
+ int dict_enum ;
  ref rvalue [ 2 ] ;
  int cname , colorant_number ;
  byte * pname ;
  uint name_size ;
  int halftonetype , type = 0 ;
  gs_gstate * pgs = igs ;
- int space_index = r_space_index ( op - 1 ) ;
+ int space_index ;
+ if ( ref_stack_count ( & o_stack ) < 2 ) return_error ( gs_error_stackunderflow ) ;
+ check_type ( * op , t_dictionary ) ;
+ check_type ( * ( op - 1 ) , t_dictionary ) ;
+ dict_enum = dict_first ( op ) ;
+ space_index = r_space_index ( op - 1 ) ;
  mem = ( gs_memory_t * ) idmemory -> spaces_indexed [ space_index ] ;
  check_type ( * op , t_dictionary ) ;
  check_dict_read ( * op ) ;
  check_type ( op [ - 1 ] , t_dictionary ) ;
  check_dict_read ( op [ - 1 ] ) ;
```

## reveal_clean_13902_5669
- **IDs**: `reveal:train:13902` -> `reveal:train:5669` | **func**: `main` | **project**: `chrome` | **sim**: 0.9993 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:13902
+++ reveal:train:5669
@@ -111,11 +111,11 @@
  }
  else if ( strncmp ( encoder -> name , "vp9" , 3 ) == 0 ) {
  vpx_codec_control ( & codec , VP8E_SET_CPUUSED , speed ) ;
  vpx_codec_control ( & codec , VP9E_SET_AQ_MODE , 3 ) ;
  vpx_codec_control ( & codec , VP9E_SET_FRAME_PERIODIC_BOOST , 0 ) ;
- vpx_codec_control ( & codec , VP8E_SET_NOISE_SENSITIVITY , 0 ) ;
+ vpx_codec_control ( & codec , VP9E_SET_NOISE_SENSITIVITY , 0 ) ;
  if ( vpx_codec_control ( & codec , VP9E_SET_SVC , 1 ) ) {
  die_codec ( & codec , "Failed to set SVC" ) ;
  }
  }
  vpx_codec_control ( & codec , VP8E_SET_STATIC_THRESHOLD , 1 ) ;
```

## reveal_clean_13908_14988
- **IDs**: `reveal:train:13908` -> `reveal:train:14988` | **func**: `pchip_write` | **project**: `debian` | **sim**: 0.9796 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13908
+++ reveal:train:14988
@@ -1,8 +1,7 @@
 static void pchip_write ( void * opaque , hwaddr addr , uint64_t v32 , unsigned size ) {
  TyphoonState * s = opaque ;
- CPUState * cs ;
  uint64_t val , oldval ;
  if ( addr & 4 ) {
  val = v32 << 32 | s -> latch_tmp ;
  addr ^= 4 ;
  }
@@ -45,10 +44,9 @@
  case 0x0400 : break ;
  case 0x0440 : break ;
  case 0x0480 : break ;
  case 0x04c0 : break ;
  case 0x0500 : case 0x0540 : case 0x0800 : break ;
- default : cs = CPU ( alpha_env_get_cpu ( cpu_single_env ) ) ;
- cpu_unassigned_access ( cs , addr , true , false , 0 , size ) ;
+ default : cpu_unassigned_access ( current_cpu , addr , true , false , 0 , size ) ;
  return ;
  }
  }
```

## reveal_clean_13913_1773
- **IDs**: `reveal:train:13913` -> `reveal:train:1773` | **func**: `elf_get_dynamic_info` | **project**: `debian` | **sim**: 0.9821 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:13913
+++ reveal:train:1773
@@ -1,17 +1,19 @@
 static # else auto # endif inline void __attribute__ ( ( unused , always_inline ) ) elf_get_dynamic_info ( struct link_map * l , ElfW ( Dyn ) * temp ) {
  ElfW ( Dyn ) * dyn = l -> l_ld ;
  ElfW ( Dyn ) * * info ;
- # ifndef RTLD_BOOTSTRAP if ( dyn == NULL ) return ;
+ # if __ELF_NATIVE_CLASS == 32 typedef Elf32_Word d_tag_utype ;
+ # elif __ELF_NATIVE_CLASS == 64 typedef Elf64_Xword d_tag_utype ;
+ # endif # ifndef RTLD_BOOTSTRAP if ( dyn == NULL ) return ;
  # endif info = l -> l_info ;
  while ( dyn -> d_tag != DT_NULL ) {
- if ( ( Elf32_Word ) dyn -> d_tag < DT_NUM ) info [ dyn -> d_tag ] = dyn ;
+ if ( ( d_tag_utype ) dyn -> d_tag < DT_NUM ) info [ dyn -> d_tag ] = dyn ;
  else if ( dyn -> d_tag >= DT_LOPROC && dyn -> d_tag < DT_LOPROC + DT_THISPROCNUM ) info [ dyn -> d_tag - DT_LOPROC + DT_NUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_VERSIONTAGIDX ( dyn -> d_tag ) < DT_VERSIONTAGNUM ) info [ VERSYMIDX ( dyn -> d_tag ) ] = dyn ;
- else if ( ( Elf32_Word ) DT_EXTRATAGIDX ( dyn -> d_tag ) < DT_EXTRANUM ) info [ DT_EXTRATAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_VALTAGIDX ( dyn -> d_tag ) < DT_VALNUM ) info [ DT_VALTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM ] = dyn ;
- else if ( ( Elf32_Word ) DT_ADDRTAGIDX ( dyn -> d_tag ) < DT_ADDRNUM ) info [ DT_ADDRTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM + DT_VALNUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_VERSIONTAGIDX ( dyn -> d_tag ) < DT_VERSIONTAGNUM ) info [ VERSYMIDX ( dyn -> d_tag ) ] = dyn ;
+ else if ( ( d_tag_utype ) DT_EXTRATAGIDX ( dyn -> d_tag ) < DT_EXTRANUM ) info [ DT_EXTRATAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_VALTAGIDX ( dyn -> d_tag ) < DT_VALNUM ) info [ DT_VALTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM ] = dyn ;
+ else if ( ( d_tag_utype ) DT_ADDRTAGIDX ( dyn -> d_tag ) < DT_ADDRNUM ) info [ DT_ADDRTAGIDX ( dyn -> d_tag ) + DT_NUM + DT_THISPROCNUM + DT_VERSIONTAGNUM + DT_EXTRANUM + DT_VALNUM ] = dyn ;
  ++ dyn ;
  }
  # define DL_RO_DYN_TEMP_CNT 8 # ifndef DL_RO_DYN_SECTION if ( l -> l_addr != 0 ) {
  ElfW ( Addr ) l_addr = l -> l_addr ;
  int cnt = 0 ;
```

## reveal_clean_13943_8124
- **IDs**: `reveal:train:13943` -> `reveal:train:8124` | **func**: `parseDummy` | **project**: `debian` | **sim**: 0.8736 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:13943
+++ reveal:train:8124
@@ -1,11 +1,11 @@
 static OFCondition parseDummy ( unsigned char * buf , unsigned long * itemLength , unsigned long availData ) {
+ if ( availData < 4 ) return makeLengthError ( "dummy item" , availData , 4 ) ;
  unsigned short userLength ;
- if ( availData < 4 ) return makeLengthError ( "dummy item" , availData , 4 ) ;
  buf ++ ;
  buf ++ ;
  EXTRACT_SHORT_BIG ( buf , userLength ) ;
  buf += 2 ;
+ * itemLength = userLength + 4 ;
  if ( availData - 4 < userLength ) return makeLengthError ( "dummy item" , availData , 0 , userLength ) ;
- * itemLength = userLength + 4 ;
  return EC_Normal ;
  }
```

## reveal_clean_13957_12509
- **IDs**: `reveal:train:13957` -> `reveal:train:12509` | **func**: `dissect_h225_FastStart_item` | **project**: `debian` | **sim**: 0.9369 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:13957
+++ reveal:train:12509
@@ -7,11 +7,13 @@
  if ( value_tvb && tvb_reported_length ( value_tvb ) ) {
  dissect_h245_FastStart_OLC ( value_tvb , actx -> pinfo , tree , codec_str ) ;
  }
  h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
- g_snprintf ( h225_pi -> frame_label , 50 , "%s %s" , h225_pi -> frame_label , codec_str ) ;
+ char temp [ 50 ] ;
+ g_snprintf ( temp , 50 , "%s %s" , h225_pi -> frame_label , codec_str ) ;
+ g_strlcpy ( h225_pi -> frame_label , temp , 50 ) ;
  h225_pi -> is_faststart = TRUE ;
  }
  contains_faststart = TRUE ;
  return offset ;
  }
```

## reveal_clean_14032_13927
- **IDs**: `reveal:train:14032` -> `reveal:train:13927` | **func**: `dec_build_inter_predictors` | **project**: `chrome` | **sim**: 0.8812 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14032
+++ reveal:train:13927
@@ -1,8 +1,8 @@
 static void dec_build_inter_predictors ( MACROBLOCKD * xd , int plane , int block , int bw , int bh , int x , int y , int w , int h , int mi_x , int mi_y ) {
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- const MODE_INFO * mi = xd -> mi [ 0 ] ;
+ const MODE_INFO * mi = xd -> mi [ 0 ] . src_mi ;
  const int is_compound = has_second_ref ( & mi -> mbmi ) ;
  const InterpKernel * kernel = vp9_get_interp_kernel ( mi -> mbmi . interp_filter ) ;
  int ref ;
  for ( ref = 0 ;
  ref < 1 + is_compound ;
@@ -71,13 +71,29 @@
  y1 += VP9_INTERP_EXTEND ;
  y_pad = 1 ;
  }
  if ( x0 < 0 || x0 > frame_width - 1 || x1 < 0 || x1 > frame_width - 1 || y0 < 0 || y0 > frame_height - 1 || y1 < 0 || y1 > frame_height - 1 ) {
  uint8_t * buf_ptr1 = ref_frame + y0 * pre_buf -> stride + x0 ;
+ # if CONFIG_VP9_HIGHBITDEPTH if ( xd -> cur_buf -> flags & YV12_FLAG_HIGHBITDEPTH ) {
+ high_build_mc_border ( buf_ptr1 , pre_buf -> stride , xd -> mc_buf_high , x1 - x0 + 1 , x0 , y0 , x1 - x0 + 1 , y1 - y0 + 1 , frame_width , frame_height ) ;
+ buf_stride = x1 - x0 + 1 ;
+ buf_ptr = CONVERT_TO_BYTEPTR ( xd -> mc_buf_high ) + y_pad * 3 * buf_stride + x_pad * 3 ;
+ }
+ else {
  build_mc_border ( buf_ptr1 , pre_buf -> stride , xd -> mc_buf , x1 - x0 + 1 , x0 , y0 , x1 - x0 + 1 , y1 - y0 + 1 , frame_width , frame_height ) ;
  buf_stride = x1 - x0 + 1 ;
  buf_ptr = xd -> mc_buf + y_pad * 3 * buf_stride + x_pad * 3 ;
  }
+ # else build_mc_border ( buf_ptr1 , pre_buf -> stride , xd -> mc_buf , x1 - x0 + 1 , x0 , y0 , x1 - x0 + 1 , y1 - y0 + 1 , frame_width , frame_height ) ;
+ buf_stride = x1 - x0 + 1 ;
+ buf_ptr = xd -> mc_buf + y_pad * 3 * buf_stride + x_pad * 3 ;
+ # endif }
  }
+ # if CONFIG_VP9_HIGHBITDEPTH if ( xd -> cur_buf -> flags & YV12_FLAG_HIGHBITDEPTH ) {
+ high_inter_predictor ( buf_ptr , buf_stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys , xd -> bd ) ;
+ }
+ else {
  inter_predictor ( buf_ptr , buf_stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys ) ;
  }
+ # else inter_predictor ( buf_ptr , buf_stride , dst , dst_buf -> stride , subpel_x , subpel_y , sf , w , h , ref , kernel , xs , ys ) ;
+ # endif }
  }
```

## reveal_clean_14073_4391
- **IDs**: `reveal:train:14073` -> `reveal:train:4391` | **func**: `mi_repair_by_sort` | **project**: `debian` | **sim**: 0.9899 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `int mi_repair_by_sort ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick )`
- **after_sig**: `int mi_repair_by_sort ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick , my_bool no_copy_stat )`
```diff
--- reveal:train:14073
+++ reveal:train:4391
@@ -1,6 +1,6 @@
-int mi_repair_by_sort ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick ) {
+int mi_repair_by_sort ( MI_CHECK * param , register MI_INFO * info , const char * name , int rep_quick , my_bool no_copy_stat ) {
  int got_error ;
  uint i ;
  ulong length ;
  ha_rows start_records ;
  my_off_t new_header_length , del ;
@@ -175,13 +175,16 @@
  if ( & share -> state . state != info -> state ) memcpy ( & share -> state . state , info -> state , sizeof ( * info -> state ) ) ;
  err : got_error |= flush_blocks ( param , share -> key_cache , share -> kfile ) ;
  ( void ) end_io_cache ( & info -> rec_cache ) ;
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

## reveal_clean_14116_8756
- **IDs**: `reveal:train:14116` -> `reveal:train:8756` | **func**: `test_rfc822_parse_content_param` | **project**: `debian` | **sim**: 0.9889 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:14116
+++ reveal:train:8756
@@ -27,9 +27,10 @@
  while ( ( ret = rfc822_parse_content_param ( & parser , & key , & value ) ) > 0 && i < N_ELEMENTS ( output ) ) {
  test_assert_idx ( strcmp ( output [ i ] . key , key ) == 0 , i ) ;
  test_assert_idx ( strcmp ( output [ i ] . value , value ) == 0 , i ) ;
  i ++ ;
  }
+ rfc822_parser_deinit ( & parser ) ;
  test_assert ( ret == 0 ) ;
  test_assert ( i == N_ELEMENTS ( output ) ) ;
  test_end ( ) ;
  }
```

## reveal_clean_14167_3986
- **IDs**: `reveal:train:14167` -> `reveal:train:3986` | **func**: `dissect_pvfs2_getconfig_response` | **project**: `debian` | **sim**: 0.9909 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14167
+++ reveal:train:3986
@@ -17,10 +17,13 @@
  offset += 4 ;
  total_config_bytes = tvb_get_letohl ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_pvfs_getconfig_response_config_bytes , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  offset += 4 ;
  ptr = tvb_get_ptr ( tvb , offset , total_config_bytes ) ;
+ if ( ! ptr ) {
+ return offset ;
+ }
  length_remaining = tvb_captured_length_remaining ( tvb , offset ) ;
  if ( length_remaining < total_config_bytes ) {
  total_config_bytes = length_remaining ;
  }
  bytes_processed = 0 ;
```

## reveal_clean_14181_9717
- **IDs**: `reveal:train:14181` -> `reveal:train:9717` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9586 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:14181
+++ reveal:train:9717
@@ -1,19 +1,17 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  int h , w , ret ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  const uint8_t * psrc = avpkt -> data ;
  uint16_t * y , * u , * v ;
  int aligned_width = ( ( avctx -> width + 47 ) / 48 ) * 48 ;
  int stride = aligned_width * 8 / 3 ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < stride * avctx -> height ) {
  av_log ( avctx , AV_LOG_ERROR , "packet too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
- pic -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , pic ) ) < 0 ) return ret ;
+ if ( ( ret = ff_get_buffer ( avctx , pic , 0 ) ) < 0 ) return ret ;
  y = ( uint16_t * ) pic -> data [ 0 ] ;
  u = ( uint16_t * ) pic -> data [ 1 ] ;
  v = ( uint16_t * ) pic -> data [ 2 ] ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
  pic -> key_frame = 1 ;
@@ -52,8 +50,7 @@
  y += pic -> linesize [ 0 ] / 2 - avctx -> width ;
  u += pic -> linesize [ 1 ] / 2 - avctx -> width / 2 ;
  v += pic -> linesize [ 2 ] / 2 - avctx -> width / 2 ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * avctx -> coded_frame ;
  return avpkt -> size ;
  }
```

## reveal_clean_14184_15540
- **IDs**: `reveal:train:14184` -> `reveal:train:15540` | **func**: `filter_block_plane_non420` | **project**: `chrome` | **sim**: 0.9985 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void filter_block_plane_non420 ( VP9_COMMON * cm , struct macroblockd_plane * plane , MODE_INFO * * mi_8x8 , int mi_row , int mi_col )`
- **after_sig**: `static void filter_block_plane_non420 ( VP9_COMMON * cm , struct macroblockd_plane * plane , MODE_INFO * mi_8x8 , int mi_row , int mi_col )`
```diff
--- reveal:train:14184
+++ reveal:train:15540
@@ -1,6 +1,6 @@
-static void filter_block_plane_non420 ( VP9_COMMON * cm , struct macroblockd_plane * plane , MODE_INFO * * mi_8x8 , int mi_row , int mi_col ) {
+static void filter_block_plane_non420 ( VP9_COMMON * cm , struct macroblockd_plane * plane , MODE_INFO * mi_8x8 , int mi_row , int mi_col ) {
  const int ss_x = plane -> subsampling_x ;
  const int ss_y = plane -> subsampling_y ;
  const int row_step = 1 << ss_x ;
  const int col_step = 1 << ss_y ;
  const int row_step_stride = cm -> mi_stride * row_step ;
@@ -28,11 +28,11 @@
  unsigned int mask_4x4_c = 0 ;
  unsigned int border_mask ;
  for ( c = 0 ;
  c < MI_BLOCK_SIZE && mi_col + c < cm -> mi_cols ;
  c += col_step ) {
- const MODE_INFO * mi = mi_8x8 [ c ] ;
+ const MODE_INFO * mi = mi_8x8 [ c ] . src_mi ;
  const BLOCK_SIZE sb_type = mi [ 0 ] . mbmi . sb_type ;
  const int skip_this = mi [ 0 ] . mbmi . skip && is_inter_block ( & mi [ 0 ] . mbmi ) ;
  const int block_edge_left = ( num_4x4_blocks_wide_lookup [ sb_type ] > 1 ) ? ! ( c & ( num_8x8_blocks_wide_lookup [ sb_type ] - 1 ) ) : 1 ;
  const int skip_this_c = skip_this && ! block_edge_left ;
  const int block_edge_above = ( num_4x4_blocks_high_lookup [ sb_type ] > 1 ) ? ! ( r & ( num_8x8_blocks_high_lookup [ sb_type ] - 1 ) ) : 1 ;
```

## reveal_clean_14252_10298
- **IDs**: `reveal:train:14252` -> `reveal:train:10298` | **func**: `sexp_data_to_mpi` | **project**: `debian` | **sim**: 0.9945 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14252
+++ reveal:train:10298
@@ -63,11 +63,15 @@
  gcry_sexp_release ( list ) ;
  }
  else rc = GPG_ERR_INV_OBJ ;
  if ( rc ) goto leave ;
  value = gcry_sexp_nth_buffer ( lvalue , 1 , & valuelen ) ;
- if ( ! value ) rc = GPG_ERR_INV_OBJ ;
+ if ( ! value ) {
+ valuelen = 0 ;
+ value = gcry_malloc ( 1 ) ;
+ if ( ! value ) rc = gpg_err_code_from_syserror ( ) ;
+ }
  else if ( ( valuelen * 8 ) < valuelen ) {
  gcry_free ( value ) ;
  rc = GPG_ERR_TOO_LARGE ;
  }
  if ( rc ) goto leave ;
```

## reveal_clean_14295_13413
- **IDs**: `reveal:train:14295` -> `reveal:train:13413` | **func**: `kadm5_delete_policy` | **project**: `debian` | **sim**: 0.9225 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:14295
+++ reveal:train:13413
@@ -7,14 +7,10 @@
  if ( name == ( kadm5_policy_t ) NULL ) return EINVAL ;
  if ( strlen ( name ) == 0 ) return KADM5_BAD_POLICY ;
  ret = krb5_db_get_policy ( handle -> context , name , & entry ) ;
  if ( ret == KRB5_KDB_NOENTRY ) return KADM5_UNK_POLICY ;
  else if ( ret ) return ret ;
- if ( entry -> policy_refcnt != 0 ) {
- krb5_db_free_policy ( handle -> context , entry ) ;
- return KADM5_POLICY_REF ;
- }
  krb5_db_free_policy ( handle -> context , entry ) ;
  ret = krb5_db_delete_policy ( handle -> context , name ) ;
  if ( ret == KRB5_KDB_POLICY_REF ) ret = KADM5_POLICY_REF ;
  return ( ret == 0 ) ? KADM5_OK : ret ;
  }
```

## reveal_clean_14314_4842
- **IDs**: `reveal:train:14314` -> `reveal:train:4842` | **func**: `fill_decode_caches` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:14314
+++ reveal:train:4842
@@ -35,11 +35,11 @@
  h -> topleft_samples_available &= 0xFF5F ;
  h -> left_samples_available &= 0xFF5F ;
  }
  }
  else {
- int left_typei = h -> cur_pic . f . mb_type [ left_xy [ LTOP ] + h -> mb_stride ] ;
+ int left_typei = h -> cur_pic . mb_type [ left_xy [ LTOP ] + h -> mb_stride ] ;
  assert ( left_xy [ LTOP ] == left_xy [ LBOT ] ) ;
  if ( ! ( ( left_typei & type_mask ) && ( left_type [ LTOP ] & type_mask ) ) ) {
  h -> topleft_samples_available &= 0xDF5F ;
  h -> left_samples_available &= 0x5F5F ;
  }
@@ -137,13 +137,13 @@
  int b_stride = h -> b_stride ;
  for ( list = 0 ;
  list < h -> list_count ;
  list ++ ) {
  int8_t * ref_cache = & h -> ref_cache [ list ] [ scan8 [ 0 ] ] ;
- int8_t * ref = h -> cur_pic . f . ref_index [ list ] ;
+ int8_t * ref = h -> cur_pic . ref_index [ list ] ;
  int16_t ( * mv_cache ) [ 2 ] = & h -> mv_cache [ list ] [ scan8 [ 0 ] ] ;
- int16_t ( * mv ) [ 2 ] = h -> cur_pic . f . motion_val [ list ] ;
+ int16_t ( * mv ) [ 2 ] = h -> cur_pic . motion_val [ list ] ;
  if ( ! USES_LIST ( mb_type , list ) ) continue ;
  assert ( ! ( IS_DIRECT ( mb_type ) && ! h -> direct_spatial_mv_pred ) ) ;
  if ( USES_LIST ( top_type , list ) ) {
  const int b_xy = h -> mb2b_xy [ top_xy ] + 3 * b_stride ;
  AV_COPY128 ( mv_cache [ 0 - 1 * 8 ] , mv [ b_xy + 0 ] ) ;
```

## reveal_clean_14323_2715
- **IDs**: `reveal:train:14323` -> `reveal:train:2715` | **func**: `_UTF7Reset` | **project**: `chrome` | **sim**: 0.991 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF7Reset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _UTF7Reset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:14323
+++ reveal:train:2715
@@ -1,6 +1,6 @@
-static void _UTF7Reset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _UTF7Reset ( UConverter * cnv , UConverterResetChoice choice ) {
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  cnv -> toUnicodeStatus = 0x1000000 ;
  cnv -> toULength = 0 ;
  }
  if ( choice != UCNV_RESET_TO_UNICODE ) {
```

## reveal_clean_14357_2459
- **IDs**: `reveal:train:14357` -> `reveal:train:2459` | **func**: `parse_CRestrictionArray` | **project**: `debian` | **sim**: 0.9871 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int parse_CRestrictionArray ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
- **after_sig**: `static int parse_CRestrictionArray ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
```diff
--- reveal:train:14357
+++ reveal:train:2459
@@ -1,6 +1,6 @@
-static int parse_CRestrictionArray ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
+static int parse_CRestrictionArray ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
  guint8 present , count ;
  proto_tree * tree ;
  proto_item * item ;
  const char * txt ;
  va_list ap ;
@@ -20,11 +20,11 @@
  offset = parse_padding ( tvb , offset , 4 , pad_tree , "paddingCRestrictionPresent" ) ;
  for ( i = 0 ;
  i < count ;
  i ++ ) {
  struct CRestriction r ;
- offset = parse_CRestriction ( tvb , offset , tree , pad_tree , & r , "Restriction[%d]" , i ) ;
+ offset = parse_CRestriction ( tvb , pinfo , offset , tree , pad_tree , & r , "Restriction[%d]" , i ) ;
  }
  }
  proto_item_set_end ( item , tvb , offset ) ;
  return offset ;
  }
```

## reveal_clean_14359_13192
- **IDs**: `reveal:train:14359` -> `reveal:train:13192` | **func**: `rd_pick_sb_modes` | **project**: `chrome` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:14359
+++ reveal:train:13192
@@ -17,11 +17,11 @@
  * totaldist = 0 ;
  return ;
  }
  }
  set_offsets ( cpi , tile , mi_row , mi_col , bsize ) ;
- mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  mbmi -> sb_type = bsize ;
  for ( i = 0 ;
  i < MAX_MB_PLANE ;
  ++ i ) {
  p [ i ] . coeff = ctx -> coeff_pbuf [ i ] [ 0 ] ;
```

## reveal_clean_14371_6129
- **IDs**: `reveal:train:14371` -> `reveal:train:6129` | **func**: `_UTF16LEOpen` | **project**: `chrome` | **sim**: 0.9362 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static void _UTF16LEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF16LEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:14371
+++ reveal:train:6129
@@ -1,6 +1,7 @@
-static void _UTF16LEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF16LEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
+ ( void ) pArgs ;
  if ( UCNV_GET_VERSION ( cnv ) <= 1 ) {
  _UTF16LEReset ( cnv , UCNV_RESET_BOTH ) ;
  }
  else {
  * pErrorCode = U_ILLEGAL_ARGUMENT_ERROR ;
```

## reveal_clean_14384_6342
- **IDs**: `reveal:train:14384` -> `reveal:train:6342` | **func**: `dissect_rtp_rfc2198` | **project**: `debian` | **sim**: 0.9736 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:14384
+++ reveal:train:6342
@@ -7,11 +7,11 @@
  proto_tree * rfc2198_tree = NULL ;
  proto_tree * rfc2198_hdr_tree = NULL ;
  rfc2198_hdr * hdr_last , * hdr_new ;
  rfc2198_hdr * hdr_chain = NULL ;
  struct _rtp_conversation_info * p_conv_data = NULL ;
- gchar * payload_type_str ;
+ const gchar * payload_type_str ;
  p_conv_data = ( struct _rtp_conversation_info * ) p_get_proto_data ( wmem_file_scope ( ) , pinfo , proto_rtp , 0 ) ;
  ti = proto_tree_add_text ( tree , tvb , offset , - 1 , "RFC 2198: Redundant Audio Data" ) ;
  rfc2198_tree = proto_item_add_subtree ( ti , ett_rtp_rfc2198 ) ;
  hdr_last = NULL ;
  cnt = 0 ;
@@ -23,15 +23,11 @@
  octet1 = tvb_get_guint8 ( tvb , offset ) ;
  hdr_new -> pt = RTP_PAYLOAD_TYPE ( octet1 ) ;
  hdr_follow = ( octet1 & 0x80 ) ;
  if ( ( hdr_new -> pt > 95 ) && ( hdr_new -> pt < 128 ) ) {
  if ( p_conv_data && p_conv_data -> rtp_dyn_payload ) {
- encoding_name_and_rate_t * encoding_name_and_rate_pt = NULL ;
- encoding_name_and_rate_pt = ( encoding_name_and_rate_t * ) g_hash_table_lookup ( p_conv_data -> rtp_dyn_payload , & hdr_new -> pt ) ;
- if ( encoding_name_and_rate_pt ) {
- payload_type_str = encoding_name_and_rate_pt -> encoding_name ;
- }
+ payload_type_str = rtp_dyn_payload_get_name ( p_conv_data -> rtp_dyn_payload , hdr_new -> pt ) ;
  }
  }
  ti = proto_tree_add_text ( rfc2198_tree , tvb , offset , ( hdr_follow ) ? 4 : 1 , "Header %u" , cnt ) ;
  rfc2198_hdr_tree = proto_item_add_subtree ( ti , ett_rtp_rfc2198_hdr ) ;
  proto_tree_add_item ( rfc2198_hdr_tree , hf_rtp_rfc2198_follow , tvb , offset , 1 , ENC_BIG_ENDIAN ) ;
```

## reveal_clean_14388_11565
- **IDs**: `reveal:train:14388` -> `reveal:train:11565` | **func**: `vp9_idct16x16_1_add_c` | **project**: `chrome` | **sim**: 0.9709 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct16x16_1_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_idct16x16_1_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:14388
+++ reveal:train:11565
@@ -1,9 +1,9 @@
-void vp9_idct16x16_1_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
+void vp9_idct16x16_1_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
  int i , j ;
- int a1 ;
- int16_t out = dct_const_round_shift ( input [ 0 ] * cospi_16_64 ) ;
+ tran_high_t a1 ;
+ tran_low_t out = dct_const_round_shift ( input [ 0 ] * cospi_16_64 ) ;
  out = dct_const_round_shift ( out * cospi_16_64 ) ;
  a1 = ROUND_POWER_OF_TWO ( out , 6 ) ;
  for ( j = 0 ;
  j < 16 ;
  ++ j ) {
```

## reveal_clean_14420_16412
- **IDs**: `reveal:train:14420` -> `reveal:train:16412` | **func**: `mode` | **project**: `debian` | **sim**: 0.9971 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (bounds_check)
```diff
--- reveal:train:14420
+++ reveal:train:16412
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
@@ -507,12 +511,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  cctx -> tls_aad_len = arg ;
  {
  uint16_t len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_CCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_CCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= cctx -> M ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < cctx -> M ) return 0 ;
+ len -= cctx -> M ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return cctx -> M ;
  case EVP_CTRL_CCM_SET_IV_FIXED : if ( arg != EVP_CCM_TLS_FIXED_IV_LEN ) return 0 ;
```

## reveal_clean_14447_2134
- **IDs**: `reveal:train:14447` -> `reveal:train:2134` | **func**: `main` | **project**: `debian` | **sim**: 0.9858 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:14447
+++ reveal:train:2134
@@ -9,8 +9,9 @@
  set_get_point ( ) ;
  context_alloc ( ) ;
  context_param ( ) ;
  basic_ec_math ( ) ;
  basic_ec_math_simplified ( ) ;
+ twistededwards_math ( ) ;
  show ( "All tests completed. Errors: %d\n" , error_count ) ;
  return error_count ? 1 : 0 ;
  }
```

## reveal_clean_14459_18156
- **IDs**: `reveal:train:14459` -> `reveal:train:18156` | **func**: `UConverter_fromUnicode_CompoundText_OFFSETS` | **project**: `chrome` | **sim**: 0.9993 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void UConverter_fromUnicode_CompoundText_OFFSETS ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV UConverter_fromUnicode_CompoundText_OFFSETS ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:14459
+++ reveal:train:18156
@@ -1,6 +1,6 @@
-static void UConverter_fromUnicode_CompoundText_OFFSETS ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV UConverter_fromUnicode_CompoundText_OFFSETS ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
  UConverter * cnv = args -> converter ;
  uint8_t * target = ( uint8_t * ) args -> target ;
  const uint8_t * targetLimit = ( const uint8_t * ) args -> targetLimit ;
  const UChar * source = args -> source ;
  const UChar * sourceLimit = args -> sourceLimit ;
```

## reveal_clean_14476_7173
- **IDs**: `reveal:train:14476` -> `reveal:train:7173` | **func**: `ff_mpeg4_set_one_direct_mv` | **project**: `debian` | **sim**: 0.9948 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:14476
+++ reveal:train:7173
@@ -1,20 +1,20 @@
 static inline void ff_mpeg4_set_one_direct_mv ( MpegEncContext * s , int mx , int my , int i ) {
  int xy = s -> block_index [ i ] ;
  uint16_t time_pp = s -> pp_time ;
  uint16_t time_pb = s -> pb_time ;
  int p_mx , p_my ;
- p_mx = s -> next_picture . f . motion_val [ 0 ] [ xy ] [ 0 ] ;
+ p_mx = s -> next_picture . motion_val [ 0 ] [ xy ] [ 0 ] ;
  if ( ( unsigned ) ( p_mx + tab_bias ) < tab_size ) {
  s -> mv [ 0 ] [ i ] [ 0 ] = s -> direct_scale_mv [ 0 ] [ p_mx + tab_bias ] + mx ;
  s -> mv [ 1 ] [ i ] [ 0 ] = mx ? s -> mv [ 0 ] [ i ] [ 0 ] - p_mx : s -> direct_scale_mv [ 1 ] [ p_mx + tab_bias ] ;
  }
  else {
  s -> mv [ 0 ] [ i ] [ 0 ] = p_mx * time_pb / time_pp + mx ;
  s -> mv [ 1 ] [ i ] [ 0 ] = mx ? s -> mv [ 0 ] [ i ] [ 0 ] - p_mx : p_mx * ( time_pb - time_pp ) / time_pp ;
  }
- p_my = s -> next_picture . f . motion_val [ 0 ] [ xy ] [ 1 ] ;
+ p_my = s -> next_picture . motion_val [ 0 ] [ xy ] [ 1 ] ;
  if ( ( unsigned ) ( p_my + tab_bias ) < tab_size ) {
  s -> mv [ 0 ] [ i ] [ 1 ] = s -> direct_scale_mv [ 0 ] [ p_my + tab_bias ] + my ;
  s -> mv [ 1 ] [ i ] [ 1 ] = my ? s -> mv [ 0 ] [ i ] [ 1 ] - p_my : s -> direct_scale_mv [ 1 ] [ p_my + tab_bias ] ;
  }
  else {
```

## reveal_clean_14488_17365
- **IDs**: `reveal:train:14488` -> `reveal:train:17365` | **func**: `idct_put` | **project**: `debian` | **sim**: 0.9874 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static inline void idct_put ( FourXContext * f , int x , int y )`
- **after_sig**: `static inline void idct_put ( FourXContext * f , AVFrame * frame , int x , int y )`
```diff
--- reveal:train:14488
+++ reveal:train:17365
@@ -1,10 +1,10 @@
-static inline void idct_put ( FourXContext * f , int x , int y ) {
+static inline void idct_put ( FourXContext * f , AVFrame * frame , int x , int y ) {
  int16_t ( * block ) [ 64 ] = f -> block ;
- int stride = f -> current_picture -> linesize [ 0 ] >> 1 ;
+ int stride = frame -> linesize [ 0 ] >> 1 ;
  int i ;
- uint16_t * dst = ( ( uint16_t * ) f -> current_picture -> data [ 0 ] ) + y * stride + x ;
+ uint16_t * dst = ( ( uint16_t * ) frame -> data [ 0 ] ) + y * stride + x ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  block [ i ] [ 0 ] += 0x80 * 8 * 8 ;
  idct ( block [ i ] ) ;
```

## reveal_clean_14489_8413
- **IDs**: `reveal:train:14489` -> `reveal:train:8413` | **func**: `u_printf_pointer_handler` | **project**: `chrome` | **sim**: 0.966 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:14489
+++ reveal:train:8413
@@ -1,6 +1,7 @@
 static int32_t u_printf_pointer_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  UChar result [ UPRINTF_BUFFER_SIZE ] ;
  int32_t len = UPRINTF_BUFFER_SIZE ;
  ufmt_ptou ( result , & len , args [ 0 ] . ptrValue , TRUE ) ;
  return handler -> pad_and_justify ( context , info , result , len ) ;
  }
```

## reveal_clean_14501_5798
- **IDs**: `reveal:train:14501` -> `reveal:train:5798` | **func**: `write_modes_b` | **project**: `chrome` | **sim**: 0.9859 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:14501
+++ reveal:train:5798
@@ -1,11 +1,11 @@
 static void write_modes_b ( VP9_COMP * cpi , const TileInfo * const tile , vp9_writer * w , TOKENEXTRA * * tok , const TOKENEXTRA * const tok_end , int mi_row , int mi_col ) {
  const VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCKD * const xd = & cpi -> mb . e_mbd ;
  MODE_INFO * m ;
- xd -> mi = cm -> mi_grid_visible + ( mi_row * cm -> mi_stride + mi_col ) ;
- m = xd -> mi [ 0 ] ;
+ xd -> mi = cm -> mi + ( mi_row * cm -> mi_stride + mi_col ) ;
+ m = xd -> mi ;
  set_mi_row_col ( xd , tile , mi_row , num_8x8_blocks_high_lookup [ m -> mbmi . sb_type ] , mi_col , num_8x8_blocks_wide_lookup [ m -> mbmi . sb_type ] , cm -> mi_rows , cm -> mi_cols ) ;
  if ( frame_is_intra_only ( cm ) ) {
  write_mb_modes_kf ( cm , xd , xd -> mi , w ) ;
  }
  else {
```

## reveal_clean_14508_15319
- **IDs**: `reveal:train:14508` -> `reveal:train:15319` | **func**: `dissect_segment_ofstable` | **project**: `debian` | **sim**: 0.9669 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14508
+++ reveal:train:15319
@@ -1,11 +1,10 @@
 static int dissect_segment_ofstable ( tvbuff_t * tvb , int offset , packet_info * pinfo _U_ , proto_tree * tree , lbmpdm_offset_table_t * * offset_table , int encoding ) {
  proto_item * subtree_item = NULL ;
  proto_tree * subtree = NULL ;
  int datalen = 0 ;
  int seglen = 0 ;
- int datalen_remaining = 0 ;
  int ofs = 0 ;
  int field_count = 0 ;
  int idx ;
  gint32 * id_list = NULL ;
  gint32 * ofs_list = NULL ;
@@ -26,23 +25,25 @@
  idx < field_count ;
  ++ idx ) {
  id_list [ idx ] = - 1 ;
  ofs_list [ idx ] = - 1 ;
  }
- datalen_remaining = datalen ;
  ofs = offset + L_LBMPDM_SEG_HDR_T ;
  for ( idx = 0 ;
- ( idx < field_count ) && ( datalen_remaining >= L_LBMPDM_OFFSET_ENTRY_T ) ;
+ idx < field_count ;
  idx ++ , ofs += L_LBMPDM_OFFSET_ENTRY_T ) {
  proto_item * offset_item = NULL ;
  proto_tree * offset_tree = NULL ;
  offset_item = proto_tree_add_item ( subtree , hf_lbmpdm_offset_entry , tvb , ofs , L_LBMPDM_OFFSET_ENTRY_T , ENC_NA ) ;
  offset_tree = proto_item_add_subtree ( offset_item , ett_lbmpdm_offset_entry ) ;
  proto_tree_add_item ( offset_tree , hf_lbmpdm_offset_entry_id , tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_ID , L_LBMPDM_OFFSET_ENTRY_T_ID , encoding ) ;
  id_list [ idx ] = ( gint32 ) lbmpdm_fetch_uint32_encoded ( tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_ID , encoding ) ;
  proto_tree_add_item ( offset_tree , hf_lbmpdm_offset_entry_offset , tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_OFFSET , L_LBMPDM_OFFSET_ENTRY_T_OFFSET , encoding ) ;
  ofs_list [ idx ] = ( gint32 ) lbmpdm_fetch_uint32_encoded ( tvb , ofs + O_LBMPDM_OFFSET_ENTRY_T_OFFSET , encoding ) ;
+ if ( id_list [ idx ] < 0 || ofs_list [ idx ] < 0 ) {
+ THROW ( ReportedBoundsError ) ;
+ }
  if ( id_list [ idx ] > max_index ) {
  max_index = id_list [ idx ] ;
  }
  if ( ofs_list [ idx ] < min_offset ) {
  min_offset = ofs_list [ idx ] ;
```

## reveal_clean_14527_15088
- **IDs**: `reveal:train:14527` -> `reveal:train:15088` | **func**: `archive_read_format_cpio_read_header` | **project**: `debian` | **sim**: 0.9674 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14527
+++ reveal:train:15088
@@ -27,10 +27,14 @@
  r = ARCHIVE_WARN ;
  }
  cpio -> entry_offset = 0 ;
  __archive_read_consume ( a , namelength + name_pad ) ;
  if ( archive_entry_filetype ( entry ) == AE_IFLNK ) {
+ if ( cpio -> entry_bytes_remaining > 1024 * 1024 ) {
+ archive_set_error ( & a -> archive , ENOMEM , "Rejecting malformed cpio archive: symlink contents exceed 1 megabyte" ) ;
+ return ( ARCHIVE_FATAL ) ;
+ }
  h = __archive_read_ahead ( a , ( size_t ) cpio -> entry_bytes_remaining , NULL ) ;
  if ( h == NULL ) return ( ARCHIVE_FATAL ) ;
  if ( archive_entry_copy_symlink_l ( entry , ( const char * ) h , ( size_t ) cpio -> entry_bytes_remaining , sconv ) != 0 ) {
  if ( errno == ENOMEM ) {
  archive_set_error ( & a -> archive , ENOMEM , "Can't allocate memory for Linkname" ) ;
```

## reveal_clean_14543_2804
- **IDs**: `reveal:train:14543` -> `reveal:train:2804` | **func**: `create_watching_parent` | **project**: `debian` | **sim**: 0.9791 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:14543
+++ reveal:train:2804
@@ -60,24 +60,27 @@
  if ( WIFSIGNALED ( status ) ) {
  fprintf ( stderr , "%s%s\n" , strsignal ( WTERMSIG ( status ) ) , WCOREDUMP ( status ) ? _ ( " (core dumped)" ) : "" ) ;
  status = WTERMSIG ( status ) + 128 ;
  }
  else status = WEXITSTATUS ( status ) ;
+ child = ( pid_t ) - 1 ;
  }
  else if ( caught_signal ) status = caught_signal + 128 ;
  else status = 1 ;
  }
  else status = 1 ;
- if ( caught_signal ) {
+ if ( caught_signal && child != ( pid_t ) - 1 ) {
  fprintf ( stderr , _ ( "\nSession terminated, killing shell..." ) ) ;
  kill ( child , SIGTERM ) ;
  }
  cleanup_pam ( PAM_SUCCESS ) ;
  if ( caught_signal ) {
+ if ( child != ( pid_t ) - 1 ) {
  sleep ( 2 ) ;
  kill ( child , SIGKILL ) ;
  fprintf ( stderr , _ ( " ...killed.\n" ) ) ;
+ }
  switch ( caught_signal ) {
  case SIGTERM : sigaction ( SIGTERM , & oldact [ 0 ] , NULL ) ;
  break ;
  case SIGINT : sigaction ( SIGINT , & oldact [ 1 ] , NULL ) ;
  break ;
```

## reveal_clean_14559_13326
- **IDs**: `reveal:train:14559` -> `reveal:train:13326` | **func**: `read_uncompressed_header` | **project**: `chrome` | **sim**: 0.9551 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14559
+++ reveal:train:13326
@@ -28,10 +28,11 @@
  ++ i ) {
  cm -> frame_refs [ i ] . idx = - 1 ;
  cm -> frame_refs [ i ] . buf = NULL ;
  }
  setup_frame_size ( cm , rb ) ;
+ pbi -> need_resync = 0 ;
  }
  else {
  cm -> intra_only = cm -> show_frame ? 0 : vp9_rb_read_bit ( rb ) ;
  cm -> reset_frame_context = cm -> error_resilient_mode ? : vp9_rb_read_literal ( rb , 2 ) ;
  if ( cm -> intra_only ) {
@@ -43,10 +44,11 @@
  cm -> color_space = BT_601 ;
  cm -> subsampling_y = cm -> subsampling_x = 1 ;
  }
  pbi -> refresh_frame_flags = vp9_rb_read_literal ( rb , REF_FRAMES ) ;
  setup_frame_size ( cm , rb ) ;
+ pbi -> need_resync = 0 ;
  }
  else {
  pbi -> refresh_frame_flags = vp9_rb_read_literal ( rb , REF_FRAMES ) ;
  for ( i = 0 ;
  i < REFS_PER_FRAME ;
@@ -63,14 +65,18 @@
  cm -> interp_filter = read_interp_filter ( rb ) ;
  for ( i = 0 ;
  i < REFS_PER_FRAME ;
  ++ i ) {
  RefBuffer * const ref_buf = & cm -> frame_refs [ i ] ;
- vp9_setup_scale_factors_for_frame ( & ref_buf -> sf , ref_buf -> buf -> y_crop_width , ref_buf -> buf -> y_crop_height , cm -> width , cm -> height ) ;
- if ( vp9_is_scaled ( & ref_buf -> sf ) ) vp9_extend_frame_borders ( ref_buf -> buf ) ;
+ # if CONFIG_VP9_HIGHBITDEPTH vp9_setup_scale_factors_for_frame ( & ref_buf -> sf , ref_buf -> buf -> y_crop_width , ref_buf -> buf -> y_crop_height , cm -> width , cm -> height , cm -> use_highbitdepth ) ;
+ # else vp9_setup_scale_factors_for_frame ( & ref_buf -> sf , ref_buf -> buf -> y_crop_width , ref_buf -> buf -> y_crop_height , cm -> width , cm -> height ) ;
+ # endif if ( vp9_is_scaled ( & ref_buf -> sf ) ) vp9_extend_frame_borders ( ref_buf -> buf ) ;
  }
  }
+ }
+ if ( pbi -> need_resync ) {
+ vpx_internal_error ( & cm -> error , VPX_CODEC_CORRUPT_FRAME , "Keyframe / intra-only frame required to reset decoder" " state" ) ;
  }
  if ( ! cm -> error_resilient_mode ) {
  cm -> refresh_frame_context = vp9_rb_read_bit ( rb ) ;
  cm -> frame_parallel_decoding_mode = vp9_rb_read_bit ( rb ) ;
  }
```
